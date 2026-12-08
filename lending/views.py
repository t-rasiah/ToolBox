from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.http import HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .decorators import group_required
from .forms import IssueForm, ReservationForm, ReturnForm, ToolConditionForm, TrainingForm
from .models import Reservation, Tool
from .services import cancel_reservation, create_reservation, issue_reservation, return_reservation


@login_required
def catalogue(request):
    tools = Tool.objects.all().prefetch_related("reservations")
    return render(request, "lending/catalogue.html", {"tools": tools})


@group_required("Mitglied")
def reserve(request, tool_id):
    tool = get_object_or_404(Tool, pk=tool_id)
    form = ReservationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            create_reservation(member=request.user, tool_id=tool.id, **form.cleaned_data)
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Reservation wurde gespeichert.")
            return redirect("my_reservations")
    return render(request, "lending/reserve.html", {"tool": tool, "form": form})


@group_required("Mitglied")
def my_reservations(request):
    reservations = request.user.reservations.select_related("tool").all()
    return render(request, "lending/my_reservations.html", {"reservations": reservations})


@require_POST
@group_required("Mitglied")
def cancel(request, reservation_id):
    try:
        cancel_reservation(reservation_id=reservation_id, member=request.user)
    except Reservation.DoesNotExist:
        return HttpResponseForbidden("Reservation nicht gefunden oder nicht erlaubt.")
    except ValidationError as exc:
        messages.error(request, "; ".join(exc.messages))
    else:
        messages.success(request, "Reservation wurde storniert.")
    return redirect("my_reservations")


@group_required("Freiwillige")
def volunteer_dashboard(request):
    reservations = Reservation.objects.select_related("tool", "member", "member__profile").exclude(status=Reservation.Status.CANCELLED)
    members = User.objects.filter(groups__name="Mitglied").select_related("profile").order_by("username")
    tools = Tool.objects.all()
    return render(request, "lending/volunteer_dashboard.html", {"reservations": reservations, "members": members, "tools": tools})


@group_required("Freiwillige")
def issue(request, reservation_id):
    reservation = get_object_or_404(Reservation.objects.select_related("tool", "member__profile"), pk=reservation_id)
    form = IssueForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            issue_reservation(reservation_id=reservation.id, volunteer=request.user, **form.cleaned_data)
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Ausgabe wurde gespeichert.")
            return redirect("volunteer_dashboard")
    return render(request, "lending/issue.html", {"reservation": reservation, "form": form})


@group_required("Freiwillige")
def return_tool(request, reservation_id):
    reservation = get_object_or_404(Reservation.objects.select_related("tool", "member"), pk=reservation_id)
    form = ReturnForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            return_reservation(reservation_id=reservation.id, volunteer=request.user, **form.cleaned_data)
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Rücknahme und Zustand wurden gespeichert.")
            return redirect("volunteer_dashboard")
    return render(request, "lending/return.html", {"reservation": reservation, "form": form})


@group_required("Freiwillige")
def edit_training(request, user_id):
    member = get_object_or_404(User.objects.select_related("profile"), pk=user_id, groups__name="Mitglied")
    form = TrainingForm(request.POST or None, initial={"has_electric_training": member.profile.has_electric_training})
    if request.method == "POST" and form.is_valid():
        member.profile.has_electric_training = form.cleaned_data["has_electric_training"]
        member.profile.save(update_fields=["has_electric_training"])
        messages.success(request, "Einführungsstatus wurde gespeichert.")
        return redirect("volunteer_dashboard")
    return render(request, "lending/edit_training.html", {"member": member, "form": form})


@group_required("Freiwillige")
def edit_tool_condition(request, tool_id):
    tool = get_object_or_404(Tool, pk=tool_id)
    form = ToolConditionForm(request.POST or None, instance=tool)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Werkzeugzustand wurde gespeichert.")
        return redirect("volunteer_dashboard")
    return render(request, "lending/edit_tool_condition.html", {"tool": tool, "form": form})
