from .models import Watch
from django import forms
from django.contrib.auth.forms import UserCreationForm

class WatchForm(forms.ModelForm):
    class Meta:
        model = Watch
        fields = ['brand','model','reference_number','movement','case_size_mm','case_material','purchase_price','purchase_date','condition','image_url','notes']

class SignUpForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = 'Your password needs to be at least 8 characters and have a number, a capital letter and a symbol.'
        self.fields['password2'].label = 'Confirm Password'
        self.fields['password2'].help_text = ''
