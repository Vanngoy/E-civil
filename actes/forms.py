from django import forms
from .models import ActeNaissance, ActeResidence, ActeDeces, ActeMariage
from citoyens.models import Citoyen
from parametres.models import Commune, Quartier, Avenue


# ============= FORMULAIRE NAISSANCE =============

class FormulaireNaissance(forms.ModelForm):
    citoyen = forms.ModelChoiceField(
        queryset=Citoyen.objects.all().order_by('nom', 'postnom', 'prenom'),
        label='Citoyen',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True,
        empty_label="-- Sélectionner un citoyen --"
    )
    
    class Meta:
        model = ActeNaissance
        fields = [
            'citoyen',
            'nom', 'postnom', 'prenom', 'sexe',
            'date_naissance', 'heure_naissance',
            'lieu_naissance', 'commune_naissance',
            'quartier_naissance', 'avenue_naissance',
            'nom_pere', 'profession_pere',
            'nom_mere', 'profession_mere',
            'nationalite_parents',
            'declarant', 'lien_declarant',
            'observations', 'lieu_delivrance'
        ]
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'sexe': forms.Select(attrs={'class': 'form-control'}),
            'date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'heure_naissance': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'commune_naissance': forms.Select(attrs={'class': 'form-control'}),
            'quartier_naissance': forms.Select(attrs={'class': 'form-control'}),
            'avenue_naissance': forms.Select(attrs={'class': 'form-control'}),
            'nom_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du père'}),
            'profession_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession du père'}),
            'nom_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la mère'}),
            'profession_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession de la mère'}),
            'nationalite_parents': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nationalité des parents'}),
            'declarant': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du déclarant'}),
            'lien_declarant': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lien avec l\'enfant'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observations'}),
            'lieu_delivrance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de délivrance'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['commune_naissance'].queryset = Commune.objects.all()
        self.fields['commune_naissance'].empty_label = '-- Sélectionner une commune --'
        self.fields['quartier_naissance'].queryset = Quartier.objects.all()
        self.fields['quartier_naissance'].empty_label = '-- Sélectionner un quartier --'
        self.fields['avenue_naissance'].queryset = Avenue.objects.all()
        self.fields['avenue_naissance'].empty_label = '-- Sélectionner une avenue --'
        
        # Rendre les champs optionnels si le citoyen est sélectionné
        for field in ['nom', 'postnom', 'prenom', 'sexe', 'date_naissance', 'lieu_naissance']:
            self.fields[field].required = False


# ============= FORMULAIRE RÉSIDENCE =============

class FormulaireResidence(forms.ModelForm):
    citoyen = forms.ModelChoiceField(
        queryset=Citoyen.objects.all().order_by('nom', 'postnom', 'prenom'),
        label='Citoyen',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True,
        empty_label="-- Sélectionner un citoyen --"
    )
    
    class Meta:
        model = ActeResidence
        fields = [
            'citoyen',
            'nom', 'postnom', 'prenom',
            'date_naissance', 'lieu_naissance',
            'profession', 'etat_civil', 'nationalite',
            'province', 'ville',
            'commune', 'quartier', 'avenue', 'numero_maison',
            'duree_residence', 'motif_delivrance'
        ]
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'etat_civil': forms.Select(attrs={'class': 'form-control'}),
            'nationalite': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nationalité'}),
            'province': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Province'}),
            'ville': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ville'}),
            'commune': forms.Select(attrs={'class': 'form-control'}),
            'quartier': forms.Select(attrs={'class': 'form-control'}),
            'avenue': forms.Select(attrs={'class': 'form-control'}),
            'numero_maison': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'N° maison'}),
            'duree_residence': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Durée de résidence'}),
            'motif_delivrance': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Motif de délivrance'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['commune'].queryset = Commune.objects.all()
        self.fields['commune'].empty_label = '-- Sélectionner une commune --'
        self.fields['quartier'].queryset = Quartier.objects.all()
        self.fields['quartier'].empty_label = '-- Sélectionner un quartier --'
        self.fields['avenue'].queryset = Avenue.objects.all()
        self.fields['avenue'].empty_label = '-- Sélectionner une avenue --'
        
        # Rendre les champs optionnels si le citoyen est sélectionné
        for field in ['nom', 'postnom', 'prenom', 'date_naissance', 'lieu_naissance']:
            self.fields[field].required = False


# ============= FORMULAIRE DÉCÈS =============

class FormulaireDeces(forms.ModelForm):
    citoyen = forms.ModelChoiceField(
        queryset=Citoyen.objects.all().order_by('nom', 'postnom', 'prenom'),
        label='Citoyen',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True,
        empty_label="-- Sélectionner un citoyen --"
    )
    
    class Meta:
        model = ActeDeces
        fields = [
            'citoyen',
            'nom', 'postnom', 'prenom', 'sexe',
            'date_naissance', 'lieu_naissance',
            'nom_pere', 'nom_mere',
            'date_deces', 'heure_deces', 'lieu_deces',
            'cause_deces', 'profession', 'etat_civil',
            'nationalite', 'lieu_inhumation',
            'declarant', 'lien_defunt', 'observations'
        ]
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'sexe': forms.Select(attrs={'class': 'form-control'}),
            'date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'nom_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du père'}),
            'nom_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la mère'}),
            'date_deces': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'heure_deces': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'lieu_deces': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu du décès'}),
            'cause_deces': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Cause du décès'}),
            'profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'etat_civil': forms.Select(attrs={'class': 'form-control'}),
            'nationalite': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nationalité'}),
            'lieu_inhumation': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Lieu d'inhumation"}),
            'declarant': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du déclarant'}),
            'lien_defunt': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lien avec le défunt'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Observations'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Rendre les champs optionnels si le citoyen est sélectionné
        for field in ['nom', 'postnom', 'prenom', 'sexe', 'date_naissance', 'lieu_naissance']:
            self.fields[field].required = False


# ============= FORMULAIRE MARIAGE =============

class FormulaireMariage(forms.ModelForm):
    epoux = forms.ModelChoiceField(
        queryset=Citoyen.objects.all().order_by('nom', 'postnom', 'prenom'),
        label='Époux',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True,
        empty_label="-- Sélectionner l'époux --"
    )
    
    epouse = forms.ModelChoiceField(
        queryset=Citoyen.objects.all().order_by('nom', 'postnom', 'prenom'),
        label='Épouse',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True,
        empty_label="-- Sélectionner l'épouse --"
    )
    
    class Meta:
        model = ActeMariage
        fields = [
            'epoux', 'epouse',
            'date_mariage', 'lieu_mariage', 'commune_mariage',
            'epoux_nom', 'epoux_postnom', 'epoux_prenom',
            'epoux_date_naissance', 'epoux_lieu_naissance',
            'epoux_profession', 'epoux_nationalite',
            'epoux_adresse', 'epoux_nom_pere', 'epoux_nom_mere',
            'epouse_nom', 'epouse_postnom', 'epouse_prenom',
            'epouse_date_naissance', 'epouse_lieu_naissance',
            'epouse_profession', 'epouse_nationalite',
            'epouse_adresse', 'epouse_nom_pere', 'epouse_nom_mere',
            'regime_matrimonial',
            'temoin1_nom', 'temoin1_prenom', 'temoin1_profession', 'temoin1_adresse',
            'temoin2_nom', 'temoin2_prenom', 'temoin2_profession', 'temoin2_adresse',
        ]
        widgets = {
            'date_mariage': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu_mariage': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu du mariage'}),
            'commune_mariage': forms.Select(attrs={'class': 'form-control'}),
            
            'epoux_nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'epoux_postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'epoux_prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'epoux_date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'epoux_lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'epoux_profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'epoux_nationalite': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nationalité'}),
            'epoux_adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Adresse'}),
            'epoux_nom_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du père'}),
            'epoux_nom_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la mère'}),
            
            'epouse_nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'epouse_postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'epouse_prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'epouse_date_naissance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'epouse_lieu_naissance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de naissance'}),
            'epouse_profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'epouse_nationalite': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nationalité'}),
            'epouse_adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Adresse'}),
            'epouse_nom_pere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du père'}),
            'epouse_nom_mere': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la mère'}),
            
            'regime_matrimonial': forms.Select(attrs={'class': 'form-control'}),
            
            'temoin1_nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'temoin1_prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'temoin1_profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'temoin1_adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 1, 'placeholder': 'Adresse'}),
            
            'temoin2_nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'temoin2_prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'temoin2_profession': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profession'}),
            'temoin2_adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 1, 'placeholder': 'Adresse'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['commune_mariage'].queryset = Commune.objects.all()
        self.fields['commune_mariage'].empty_label = '-- Sélectionner une commune --'
        
        # Rendre les champs optionnels si les citoyens sont sélectionnés
        for field in ['epoux_nom', 'epoux_postnom', 'epoux_prenom', 'epoux_date_naissance', 'epoux_lieu_naissance']:
            self.fields[field].required = False
        for field in ['epouse_nom', 'epouse_postnom', 'epouse_prenom', 'epouse_date_naissance', 'epouse_lieu_naissance']:
            self.fields[field].required = False