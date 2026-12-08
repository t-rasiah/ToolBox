from django import forms

from .models import Reservation, Tool


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["start_at", "end_at"]
        widgets = {
            "start_at": forms.DateTimeInput(attrs={"type": "datetime-local", "step": "1800", "aria-describedby": "depot-help"}),
            "end_at": forms.DateTimeInput(attrs={"type": "datetime-local", "step": "1800", "aria-describedby": "depot-help"}),
        }


class IssueForm(forms.Form):
    deposit_confirmed = forms.BooleanField(label="Kaution von CHF 50 vorhanden", required=False)


class ReturnForm(forms.Form):
    condition = forms.ChoiceField(label="Zustand bei Rückgabe", choices=Tool.Condition.choices)


class TrainingForm(forms.Form):
    has_electric_training = forms.BooleanField(label="Einführung Elektrowerkzeuge absolviert", required=False)


class ToolConditionForm(forms.ModelForm):
    class Meta:
        model = Tool
        fields = ["condition"]
