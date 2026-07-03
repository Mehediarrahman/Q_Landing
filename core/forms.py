from django import forms
from core.models import ContactMessage


class ContactForm(forms.Form):
    name = forms.CharField(max_length=255, required=True)
    email = forms.EmailField(required=True)
    subject = forms.CharField(max_length=500, required=False)
    message = forms.CharField(widget=forms.Textarea, required=True)

    def clean_name(self):
        name = self.cleaned_data['name']
        if len(name.strip()) < 2:
            raise forms.ValidationError('Name must be at least 2 characters.')
        return name.strip()

    def clean_message(self):
        message = self.cleaned_data['message']
        if len(message.strip()) < 10:
            raise forms.ValidationError('Message must be at least 10 characters.')
        return message.strip()

    def save(self):
        return ContactMessage.objects.create(
            name=self.cleaned_data['name'],
            email=self.cleaned_data['email'],
            subject=self.cleaned_data.get('subject', ''),
            message=self.cleaned_data['message'],
        )
