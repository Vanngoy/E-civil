from django import forms
from .models import ParametreMairie

class FormulaireParametres(forms.ModelForm):
    class Meta:
        model = ParametreMairie
        fields = ['cle', 'valeur', 'fichier', 'description']
        widgets = {
            'cle': forms.TextInput(attrs={'class': 'form-control'}),
            'valeur': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'fichier': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control'}),
        }