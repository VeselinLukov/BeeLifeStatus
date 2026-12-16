from django import forms
from django.core.exceptions import ValidationError

from beehives.models import Beehive


class BeehiveBaseForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.has_apiary = self.fields['apiary'].queryset.exists()

    def clean(self):
        cleaned_data = super().clean()
        if not self.has_apiary:
            raise ValidationError("You need to have at least one apiary"
                                  "to create beehive to it.")
        return cleaned_data

    class Meta:
        model = Beehive
        exclude = ['installation_date']

        labels = {
            'beehive_number': "Beehive number",
            'beehive_type': "Beehive type",
            'current_status': 'Current status',
            'beehive_description': 'Description',
            'apiary': 'Apiary',
        }

        widgets = {
            'beehive_number': forms.NumberInput(attrs={'placeholder': 'Insert number'}),
            'beehive_type': forms.Select(),
            'current_status': forms.Select(),
            'beehive_description': forms.Textarea(
                attrs={
                    'placeholder': 'Add description (optional)'
                }),
            'apiary': forms.Select(),
        }

        error_messages = {
            'beehive_number': {
                'unique': 'Beehive number should be unique!',
            }
        }


class BeehiveCreateForm(BeehiveBaseForm):
    class Meta(BeehiveBaseForm.Meta):
        help_texts = {
            'beehive_number': "Number should be unique",
            'beehive_type': "Select your type of beehive structure",
            'current_status': "Select your current status of the colony",
            'beehive_description': "Optional. Add any description",
            'apiary': "Choose to which apiary belongs the beehive",
        }


class BeehiveUpdateForm(BeehiveBaseForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['beehive_number'].disabled = True

    class Meta(BeehiveBaseForm.Meta):
        widgets = {
            'beehive_number': forms.NumberInput(
                attrs={
                    'placeholder': 'Insert number',
                    'disabled': 'disabled',
                }),
            'beehive_type': forms.Select(),
            'current_status': forms.Select(),
            'beehive_description': forms.Textarea(
                attrs={
                    'placeholder': 'Add description (optional)'
                }),
        }

        help_texts = {
            'beehive_number': "You can't change your beehive number",
            'beehive_type': "Select your type of beehive structure",
            'current_status': "Select your current status of the colony",
            'beehive_description': "Optional. Add any description",
            'apiary': "Choose to which apiary belongs the beehive",
        }
