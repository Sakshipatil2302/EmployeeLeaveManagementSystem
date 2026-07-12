from django import forms
from .models import Leave


class LeaveForm(forms.ModelForm):

    class Meta:

        model = Leave

        fields = [
            "employee",
            "leave_type",
            "from_date",
            "to_date",
            "reason",
        ]

        widgets = {

            "employee": forms.Select(attrs={
                "class": "form-select"
            }),

            "leave_type": forms.Select(attrs={
                "class": "form-select"
            }),

            "from_date": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control"
            }),

            "to_date": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control"
            }),

            "reason": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

        }