from django import forms
from .models import notes


# CREATE
class CreateNoteForm(forms.ModelForm):
    class Meta:
        model = notes
        fields = ["title", "content"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter note title",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter note content",
                    "rows": 5,
                }
            ),
        }


# READ
class ReadNoteForm(forms.ModelForm):
    class Meta:
        model = notes
        fields = ["title", "content"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "readonly": "readonly",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "readonly": "readonly",
                    "rows": 5,
                }
            ),
            "date": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "readonly": "readonly",
                }
            ),
        }


# UPDATE
class UpdateNoteForm(forms.ModelForm):
    class Meta:
        model = notes
        fields = ["title", "content"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),
        }


# DELETE
class DeleteNoteForm(forms.ModelForm):
    class Meta:
        model = notes
        fields = []