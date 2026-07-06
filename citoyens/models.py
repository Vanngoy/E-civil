from django.db import models
from django.contrib.auth import get_user_model
from parametres.models import Commune, Quartier, Avenue, Profession, Nationalite

Agent = get_user_model()

class Citoyen(models.Model):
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
    
    # Identifiant unique
    numero_unique = models.CharField(max_length=20, unique=True)
    
    # Informations personnelles
    nom = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=200)
    province_naissance = models.CharField(max_length=100, default='Haut-Katanga')
    territoire_naissance = models.CharField(max_length=100, blank=True)
    
    # Adresse
    commune = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, blank=True)
    quartier = models.ForeignKey(Quartier, on_delete=models.SET_NULL, null=True, blank=True)
    avenue = models.ForeignKey(Avenue, on_delete=models.SET_NULL, null=True, blank=True)
    numero_maison = models.CharField(max_length=20, blank=True)
    
    # Informations complementaires
    nationalite = models.ForeignKey(Nationalite, on_delete=models.SET_NULL, null=True, blank=True)
    profession = models.ForeignKey(Profession, on_delete=models.SET_NULL, null=True, blank=True)
    etat_civil = models.CharField(max_length=20, choices=ETAT_CIVIL_CHOICES, default='CELIBATAIRE')
    telephone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    
    # Parents
    nom_pere = models.CharField(max_length=100)
    nom_mere = models.CharField(max_length=100)
    
    # Photo
    photo = models.ImageField(upload_to='citoyens/', blank=True, null=True)
    observation = models.TextField(blank=True)
    
    # Métadonnées
    agent_enregistrement = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True)
    date_enregistrement = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_enregistrement']
        indexes = [
            models.Index(fields=['nom', 'postnom', 'prenom']),
            models.Index(fields=['numero_unique']),
            models.Index(fields=['telephone']),
        ]
    
    def __str__(self):
        return f"{self.nom} {self.postnom} {self.prenom}"
    
    def save(self, *args, **kwargs):
        if not self.numero_unique:
            from actes.utils import generer_numero_unique
            self.numero_unique = generer_numero_unique()
        super().save(*args, **kwargs)
    
    @property
    def nom_complet(self):
        return f"{self.nom} {self.postnom} {self.prenom}"
    
    @property
    def adresse_complete(self):
        parties = []
        if self.avenue:
            parties.append(f"Avenue {self.avenue.nom}")
        if self.quartier:
            parties.append(f"Quartier {self.quartier.nom}")
        if self.commune:
            parties.append(f"Commune de {self.commune.nom}")
        if self.numero_maison:
            parties.append(f"N° {self.numero_maison}")
        return ", ".join(parties) if parties else "Adresse non renseignée"