from django import forms
from .models import Rover

class RoverForm(forms.ModelForm):
    class Meta:
        model = Rover
        fields = ['name', 'model', 'description', 'launch_date', 'image']
