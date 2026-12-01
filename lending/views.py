from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Tool

@login_required
def catalog(request):
    return render(request, 'lending/catalog.html', {'tools': Tool.objects.order_by('name')})
