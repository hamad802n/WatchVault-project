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
        labels = {
            'reference_number': 'Reference number (optional)',
            'case_size_mm': 'Case size in mm (optional)',
            'case_material': 'Case material (optional)',
            'purchase_price': 'Price you paid (optional)',
            'purchase_date': 'Date you bought it (optional)',
            'image_url': 'Picture link (optional)',
            'notes': 'Notes (optional)'
        }
        help_texts = {
            'brand': 'The name on the front of the watch, like Casio or Seiko.',
            'model': 'The name of the watch, like F-91W. If you don\'t know it, write something like "black sports watch".',
            'reference_number': 'A code usually found on the back of the watch or on its papers.',
            'movement': 'What makes the watch run. If it uses a battery, pick Quartz. <a href="/guide/#movement" target="_blank">Help me choose</a>',
            'case_size_mm': 'How wide the watch is, without the knob on the side.',
            'case_material': 'What the body of the watch is made of, like steel, gold or plastic.',
            'condition': 'How new the watch looks. <a href="/guide/#condition" target="_blank">Help me choose</a>',
            'image_url': 'Paste a link to a picture of the watch.',
            'notes': 'Anything you want to remember, like who gave it to you.'
        }

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['listing_type','asking_price','description']
        labels = {
            'listing_type': 'What do you want to do?',
            'asking_price': 'Price (optional)',
            'description': 'Description (optional)'
        }
        help_texts = {
            'listing_type': 'Pick For Sale to sell the watch, or Service Wanted if you need someone to fix it.',
            'asking_price': 'How much you want for the watch. Leave it empty if you only need a service.',
            'description': 'Tell people about the watch, or what needs fixing.'
        }

class ServiceRecordForm(forms.ModelForm):
    class Meta:
        model = ServiceRecord
        fields = ['service_date','service_center','cost','description']
        widgets = {
            'service_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')
        }
        labels = {
            'service_date': 'Date',
            'service_center': 'Shop name',
            'cost': 'Cost (optional)',
            'description': 'What was done? (optional)'
        }
        help_texts = {
            'service_date': 'The day the watch was fixed or checked.',
            'service_center': 'The shop or person who worked on the watch.',
            'description': 'For example: new battery, cleaning or new strap.'
        }

class SignUpForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = 'Your password needs to be at least 8 characters.'
        self.fields['password2'].label = 'Confirm Password'
        self.fields['password2'].help_text = ''
