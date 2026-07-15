from django import forms
from django.contrib.auth.forms import UserCreationForm

from newsroom.models import Newspaper, Redactor, Topic


class BootstrapFormMixin:
    """Add Bootstrap classes without requiring third-party template tags."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            widget = field.widget

            if isinstance(widget, forms.CheckboxSelectMultiple):
                widget.attrs["class"] = "list-unstyled mb-0"
            elif isinstance(widget, forms.Select):
                widget.attrs["class"] = "form-select"
            else:
                widget.attrs["class"] = "form-control"


class NewspaperForm(BootstrapFormMixin, forms.ModelForm):
    published_date = forms.DateField(
        widget=forms.DateInput(
            attrs={"type": "date"},
        )
    )

    class Meta:
        model = Newspaper
        fields = [
            "title",
            "content",
            "published_date",
            "topic",
            "publishers",
        ]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 10}),
            "publishers": forms.CheckboxSelectMultiple(),
        }


class RedactorCreationForm(BootstrapFormMixin, UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Redactor
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "years_of_experience",
        ]


class RedactorUpdateForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Redactor
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "years_of_experience",
        ]


class TopicForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Topic
        fields = ["name"]
