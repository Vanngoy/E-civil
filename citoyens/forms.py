from django import forms
from .models import Citoyen
from parametres.models import Commune, Quartier, Avenue, Profession, Nationalite

class FormulaireCitoyen(forms.ModelForm):
    class Meta:
        model = Citoyen
        fields = [
            'nom', 'postnom', 'prenom', 'sexe', 'date_naissance',
            'lieu_naissance', 'province_naissance', 'territoire_naissance',
            'commune', 'quartier', 'avenue', 'numero_maison',
            'nationalite', 'profession', 'etat_civil', 'telephone', 'email',
            'nom_pere', 'nom_mere', 'photo', 'observation'
        ]
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'sexe': forms.Select(attrs={'class': 'form-control'}),
            'date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'province_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Province'}),
            'territoire_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Territoire'}),
            'commune': forms.Select(attrs={'class': 'form-control'}),
            'quartier': forms.Select(attrs={'class': 'form-control'}),
            'avenue': forms.Select(attrs={'class': 'form-control'}),
            'numero_maison': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'N° maison'}),
            'nationalite': forms.Select(attrs={'class': 'form-control'}),
            'profession': forms.Select(attrs={'class': 'form-control'}),
            'etat_civil': forms.Select(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'nom_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du père'}),
            'nom_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la mère'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'observation': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observations'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['commune'].queryset = Commune.objects.all()
        self.fields['quartier'].queryset = Quartier.objects.all()
        self.fields['avenue'].queryset = Avenue.objects.all()
        self.fields['nationalite'].queryset = Nationalite.objects.all()
        self.fields['profession'].queryset = Profession.objects.all()
        
        for field in ['commune', 'quartier', 'avenue', 'nationalite', 'profession']:
            self.fields[field].empty_label = '-- Sélectionner --'