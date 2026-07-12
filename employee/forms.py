from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):

    class Meta:

        model = Employee

        fields = "__all__"

        widgets = {

            "employee_id": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "name": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control"
            }),

            "department": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "mobile": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "date_of_joining": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control"
            }),

            "user": forms.Select(attrs={
                "class": "form-select"
            })

        }