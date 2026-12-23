from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Ticket


class SignUpForm(UserCreationForm):
    duplicate_message = "This username is taken. Log in or choose a different username."

    def clean_username(self):
        name = self.cleaned_data["username"]
        if self._meta.model.objects.filter(username__iexact=name).exists():
            raise forms.ValidationError(self.duplicate_message)
        return name


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["title", "description", "priority", "category"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "priority": forms.Select(attrs={"class": "form-select"}),
            "category": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) < 5:
            raise forms.ValidationError("Enter a title with at least 5 characters.")
        return title
