from django import forms
from .models import Bowler

class BowlerForm(forms.ModelForm):
    class Meta:
        model = Bowler
        fields = ['name', 'country', 'bowling_style', 'matches', 
                  'innings', 'overs', 'runs_conceded', 'wickets', 
                  'maidens', 'best_bowling']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'bowling_style': forms.TextInput(attrs={'class': 'form-control'}),
            'matches': forms.NumberInput(attrs={'class': 'form-control'}),
            'innings': forms.NumberInput(attrs={'class': 'form-control'}),
            'overs': forms.NumberInput(attrs={'class': 'form-control'}),
            'runs_conceded': forms.NumberInput(attrs={'class': 'form-control'}),
            'wickets': forms.NumberInput(attrs={'class': 'form-control'}),
            'maidens': forms.NumberInput(attrs={'class': 'form-control'}),
            'best_bowling': forms.TextInput(attrs={'class': 'form-control'}),
        }