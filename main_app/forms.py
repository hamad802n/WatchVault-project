from .models import Watch, Listing, ServiceRecord
from django import forms
from django.contrib.auth.forms import UserCreationForm

class WatchForm(forms.ModelForm):
    class Meta:
        model = Watch
        fields = ['brand','model','reference_number','movement','case_size_mm','case_material','purchase_price','purchase_date','condition','image_url','notes']
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')
        }

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['listing_type','asking_price','description']

class ServiceRecordForm(forms.ModelForm):
    class Meta:
        model = ServiceRecord
        fields = ['service_date','service_center','cost','description']
        widgets = {
            'service_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')
        }

class SignUpForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = 'Your password needs to be at least 8 characters.'
        self.fields['password2'].label = 'Confirm Password'
        self.fields['password2'].help_text = ''
