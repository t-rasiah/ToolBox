"""HTTP-Schicht: GET liest, POST ändert. CSRF bleibt aktiv (Django-Middleware)."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import OperationalError, transaction
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Tool, Profile, Reservation
from .forms import PeriodForm, IssueForm, ReturnForm
from . import services


@login_required
def catalog(request):
    # F01: Verfügbarkeit für einen gewünschten Zeitraum, nicht nur Momentaufnahme.
    form = PeriodForm(request.GET or None)
    tools = Tool.objects.order_by('name')
    unavailable = set()
    if form.is_valid():
        start, end = form.cleaned_data['start'], form.cleaned_data['end']
        try:
            services.validate_period(start, end)
            unavailable = set(services.overlapping(start, end).values_list('tool_id', flat=True))
        except ValidationError as e:
            form.add_error(None, e)
    rows = [(t, 'Gesperrt' if t.blocked else ('Belegt' if t.pk in unavailable else ('Frei im Zeitraum' if form.is_bound and not form.errors else 'Zeitraum wählen'))) for t in tools]
    return render(request, 'lending/catalog.html', {'rows': rows, 'form': form, 'member': services.role(request.user,'Mitglied'), 'staff_role': services.role(request.user,'Freiwillige')})


@login_required
def booking(request, pk):
    services.require_role(request.user, 'Mitglied')
    tool = get_object_or_404(Tool, pk=pk)
    form = PeriodForm(request.POST if request.method == 'POST' else request.GET or None)
    if request.method == 'POST' and form.is_valid():
        try:
            services.reserve(request.user, tool.pk, **form.cleaned_data)
            messages.success(request, 'Reservation gespeichert.')
            return redirect('mine')
        except ValidationError as e:
            form.add_error(None, e)
        except OperationalError:
            form.add_error(None, 'Datenbank beschäftigt. Bitte erneut versuchen.')
    return render(request, 'lending/booking.html', {'tool': tool, 'form': form})


@login_required
def mine(request):
    services.require_role(request.user,'Mitglied')
    return render(request,'lending/mine.html',{'reservations':Reservation.objects.filter(member=request.user).select_related('tool').order_by('-start')})


def perform(request, action, pk, **kwargs):
    # Einheitliche Fehlerbehandlung: keine internen Datenbankdetails an Benutzer senden.
    try:
        action(request.user, pk, **kwargs)
        messages.success(request, 'Änderung gespeichert.')
    except Reservation.DoesNotExist:
        raise Http404
    except ValidationError as e:
        messages.error(request, '; '.join(e.messages))
    except OperationalError:
        messages.error(request, 'Datenbank beschäftigt. Bitte erneut versuchen.')


@login_required
@require_POST
def cancel(request, pk):
    perform(request, services.cancel, pk)
    return redirect('mine')


@login_required
def depot(request):
    # F09/F12: Telefonnummern werden nur in dieser berechtigten View geladen.
    services.require_role(request.user,'Freiwillige')
    reservations = Reservation.objects.filter(status__in=['reserved','issued']).select_related('tool','member','member__profile').order_by('start')
    return render(request,'lending/depot.html',{'reservations':reservations,'issue_form':IssueForm(),'return_form':ReturnForm(),'members':User.objects.filter(groups__name='Mitglied').order_by('username'),'blocked':Tool.objects.filter(blocked=True)})


@login_required
@require_POST
def issue(request, pk):
    services.require_role(request.user,'Freiwillige')
    form = IssueForm(request.POST)
    if form.is_valid():
        perform(request, services.issue, pk, **form.cleaned_data)
    else:
        messages.error(request,'Ungültige Kautionseingabe.')
    return redirect('depot')


@login_required
@require_POST
def take_back(request, pk):
    services.require_role(request.user,'Freiwillige')
    form = ReturnForm(request.POST)
    if form.is_valid():
        perform(request, services.take_back, pk, **form.cleaned_data)
    else:
        messages.error(request,'Ungültiger Zustand.')
    return redirect('depot')


@login_required
@require_POST
@transaction.atomic
def introduction(request, pk):
    # F17: Nur Freiwillige können eine Einführung bestätigen.
    services.require_role(request.user,'Freiwillige')
    member = get_object_or_404(User, pk=pk, groups__name='Mitglied')
    Profile.objects.update_or_create(user=member, defaults={'instructed':True})
    messages.success(request,'Einführung erfasst.')
    return redirect('depot')


@login_required
@require_POST
@transaction.atomic
def release(request, pk):
    # F11: Freigabe erst nach manueller Kontrolle/Reparatur durch Freiwillige.
    services.require_role(request.user,'Freiwillige')
    tool = get_object_or_404(Tool, pk=pk)
    tool.blocked = False
    tool.save(update_fields=['blocked'])
    messages.success(request,'Werkzeug freigegeben.')
    return redirect('depot')
