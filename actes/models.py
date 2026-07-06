from django.db import models
from django.contrib.auth import get_user_model
from citoyens.models import Citoyen
from parametres.models import Commune, Quartier, Avenue

Agent = get_user_model()

class ActeNaissance(models.Model):
    SEXE_CHOICES = (
        ('M', 'Masculin'),
        ('F', 'Feminin'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    citoyen = models.ForeignKey(Citoyen, on_delete=models.CASCADE, related_name='actes_naissance')
    
    # Informations de l'enfant
    nom = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    date_naissance = models.DateField()
    heure_naissance = models.TimeField(blank=True, null=True)
    lieu_naissance = models.CharField(max_length=200)
    commune_naissance = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, related_name='naissances')
    quartier_naissance = models.ForeignKey(Quartier, on_delete=models.SET_NULL, null=True, blank=True, related_name='naissances')
    avenue_naissance = models.ForeignKey(Avenue, on_delete=models.SET_NULL, null=True, blank=True, related_name='naissances')
    
    # Parents
    nom_pere = models.CharField(max_length=100)
    profession_pere = models.CharField(max_length=100, blank=True)
    nom_mere = models.CharField(max_length=100)
    profession_mere = models.CharField(max_length=100, blank=True)
    nationalite_parents = models.CharField(max_length=100, default='Congolaise')
    
    # Déclaration
    declarant = models.CharField(max_length=200)
    lien_declarant = models.CharField(max_length=100)
    date_declaration = models.DateField(auto_now_add=True)
    
    # Observations
    observations = models.TextField(blank=True)
    lieu_delivrance = models.CharField(max_length=200, default='Lubumbashi')
    date_delivrance = models.DateField(auto_now_add=True)
    
    # Métadonnées
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True)
    code_qr = models.TextField(blank=True)
    est_imprime = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"NAI-{self.numero} - {self.nom} {self.prenom}"
    
    def save(self, *args, **kwargs):
        if not self.numero:
            from .utils import generer_numero_naissance
            self.numero = generer_numero_naissance()
        if not self.code_qr:
            from .utils import generer_code_qr
            self.code_qr = generer_code_qr(self)
        super().save(*args, **kwargs)


class ActeResidence(models.Model):
    ETAT_CIVIL_CHOICES = (
        ('CELIBATAIRE', 'Célibataire'),
        ('MARIE', 'Marié(e)'),
        ('DIVORCE', 'Divorcé(e)'),
        ('VEUF', 'Veuf/Veuve'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    citoyen = models.ForeignKey(Citoyen, on_delete=models.CASCADE, related_name='actes_residence')
    
    nom = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=200)
    profession = models.CharField(max_length=100, blank=True)
    etat_civil = models.CharField(max_length=20, choices=ETAT_CIVIL_CHOICES, default='CELIBATAIRE')
    nationalite = models.CharField(max_length=100, default='Congolaise')
    
    # Adresse
    province = models.CharField(max_length=100, default='Haut-Katanga')
    ville = models.CharField(max_length=100, default='Lubumbashi')
    commune = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, related_name='residences')
    quartier = models.ForeignKey(Quartier, on_delete=models.SET_NULL, null=True, blank=True, related_name='residences')
    avenue = models.ForeignKey(Avenue, on_delete=models.SET_NULL, null=True, blank=True, related_name='residences')
    numero_maison = models.CharField(max_length=20, blank=True)
    
    duree_residence = models.CharField(max_length=100, blank=True)
    motif_delivrance = models.TextField(blank=True)
    date_delivrance = models.DateField(auto_now_add=True)
    
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True)
    code_qr = models.TextField(blank=True)
    est_imprime = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"RES-{self.numero} - {self.nom} {self.prenom}"
    
    def save(self, *args, **kwargs):
        if not self.numero:
            from .utils import generer_numero_residence
            self.numero = generer_numero_residence()
        if not self.code_qr:
            from .utils import generer_code_qr
            self.code_qr = generer_code_qr(self)
        super().save(*args, **kwargs)


class ActeDeces(models.Model):
    SEXE_CHOICES = (
        ('M', 'Masculin'),
        ('F', 'Feminin'),
    )
    
    ETAT_CIVIL_CHOICES = (
        ('CELIBATAIRE', 'Célibataire'),
        ('MARIE', 'Marié(e)'),
        ('DIVORCE', 'Divorcé(e)'),
        ('VEUF', 'Veuf/Veuve'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    citoyen = models.ForeignKey(Citoyen, on_delete=models.CASCADE, related_name='actes_deces')
    
    nom = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=200)
    nom_pere = models.CharField(max_length=100)
    nom_mere = models.CharField(max_length=100)
    
    date_deces = models.DateField()
    heure_deces = models.TimeField(blank=True, null=True)
    lieu_deces = models.CharField(max_length=200)
    cause_deces = models.TextField()
    profession = models.CharField(max_length=100, blank=True)
    etat_civil = models.CharField(max_length=20, choices=ETAT_CIVIL_CHOICES, default='CELIBATAIRE')
    nationalite = models.CharField(max_length=100, default='Congolaise')
    lieu_inhumation = models.CharField(max_length=200, blank=True)
    
    declarant = models.CharField(max_length=200)
    lien_defunt = models.CharField(max_length=100)
    observations = models.TextField(blank=True)
    date_delivrance = models.DateField(auto_now_add=True)
    
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True)
    code_qr = models.TextField(blank=True)
    est_imprime = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"DEC-{self.numero} - {self.nom} {self.prenom}"
    
    def save(self, *args, **kwargs):
        if not self.numero:
            from .utils import generer_numero_deces
            self.numero = generer_numero_deces()
        if not self.code_qr:
            from .utils import generer_code_qr
            self.code_qr = generer_code_qr(self)
        super().save(*args, **kwargs)


class ActeMariage(models.Model):
    REGIME_CHOICES = (
        ('COMMUNAUTE_REDUITE', 'Communauté réduite aux acquêts'),
        ('COMMUNAUTE_UNIVERSELLE', 'Communauté universelle'),
        ('SEPARATION_BIENS', 'Séparation de biens'),
        ('PARTICIPATION_ACQUETS', 'Participation aux acquêts'),
    )
    
    numero = models.CharField(max_length=20, unique=True)
    date_mariage = models.DateField()
    lieu_mariage = models.CharField(max_length=200)
    commune_mariage = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, related_name='mariages')
    
    # Époux
    epoux = models.ForeignKey(Citoyen, on_delete=models.CASCADE, related_name='mariages_epoux')
    epoux_nom = models.CharField(max_length=100)
    epoux_postnom = models.CharField(max_length=100)
    epoux_prenom = models.CharField(max_length=100)
    epoux_date_naissance = models.DateField()
    epoux_lieu_naissance = models.CharField(max_length=200)
    epoux_profession = models.CharField(max_length=100, blank=True)
    epoux_nationalite = models.CharField(max_length=100, default='Congolaise')
    epoux_adresse = models.TextField()
    epoux_nom_pere = models.CharField(max_length=100)
    epoux_nom_mere = models.CharField(max_length=100)
    
    # Épouse
    epouse = models.ForeignKey(Citoyen, on_delete=models.CASCADE, related_name='mariages_epouse')
    epouse_nom = models.CharField(max_length=100)
    epouse_postnom = models.CharField(max_length=100)
    epouse_prenom = models.CharField(max_length=100)
    epouse_date_naissance = models.DateField()
    epouse_lieu_naissance = models.CharField(max_length=200)
    epouse_profession = models.CharField(max_length=100, blank=True)
    epouse_nationalite = models.CharField(max_length=100, default='Congolaise')
    epouse_adresse = models.TextField()
    epouse_nom_pere = models.CharField(max_length=100)
    epouse_nom_mere = models.CharField(max_length=100)
    
    regime_matrimonial = models.CharField(max_length=30, choices=REGIME_CHOICES, default='COMMUNAUTE_REDUITE')
    
    temoin1_nom = models.CharField(max_length=100)
    temoin1_prenom = models.CharField(max_length=100)
    temoin1_profession = models.CharField(max_length=100, blank=True)
    temoin1_adresse = models.TextField(blank=True)
    
    temoin2_nom = models.CharField(max_length=100)
    temoin2_prenom = models.CharField(max_length=100)
    temoin2_profession = models.CharField(max_length=100, blank=True)
    temoin2_adresse = models.TextField(blank=True)
    
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True)
    code_qr = models.TextField(blank=True)
    est_imprime = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"MAR-{self.numero} - {self.epoux_nom} & {self.epouse_nom}"
    
    @property
    def nom(self):
        return f"{self.epoux_nom} & {self.epouse_nom}"
    
    def save(self, *args, **kwargs):
        if not self.numero:
            from .utils import generer_numero_mariage
            self.numero = generer_numero_mariage()
        if not self.code_qr:
            from .utils import generer_code_qr
            self.code_qr = generer_code_qr(self)
        super().save(*args, **kwargs)