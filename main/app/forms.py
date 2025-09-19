from django import forms
from .models import ContactSubmission
from .models import ReviewForm

# forms below

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactSubmission
        fields = ['name', 'email', 'message']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = ReviewForm
        fields = ['name', 'rating', 'message']

