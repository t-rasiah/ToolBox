"""F02/F04/F10: Eingaben typisieren; Geschäftslogik liegt in services.py."""
from django import forms
from .models import Reservation


class PeriodForm(forms.Form):
    start = forms.DateTimeField(label='Abholung', widget=forms.DateTimeInput(attrs={'type':'datetime-local'}, format='%Y-%m-%dT%H:%M'))
    end = forms.DateTimeField(label='Rückgabe', widget=forms.DateTimeInput(attrs={'type':'datetime-local'}, format='%Y-%m-%dT%H:%M'))


class ReturnForm(forms.Form):
    condition = forms.ChoiceField(label='Zustand', choices=Reservation.Condition.choices)


class IssueForm(forms.Form):
    deposit = forms.BooleanField(label='CHF 50 bar erhalten (Elektrowerkzeug)', required=False)
