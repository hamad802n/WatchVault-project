from .models import Watch
from django import forms

class WatchForm(forms.ModelForm):
    class Meta:
        model = Watch
        fields = ['brand','model','reference_number','movement','case_size_mm','case_material','purchase_price','purchase_date','condition','image_url','notes']
