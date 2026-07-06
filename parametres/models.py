from django.db import models

class Commune(models.Model):
    nom = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        ordering = ['nom']

class Quartier(models.Model):
    commune = models.ForeignKey(Commune, on_delete=models.CASCADE, related_name='quartiers')
    nom = models.CharField(max_length=100)
    code = models.CharField(max_length=10)
    
    class Meta:
        unique_together = ['commune', 'code']
        ordering = ['nom']
    
    def __str__(self):
        return f"{self.nom} ({self.commune.nom})"

class Avenue(models.Model):
    quartier = models.ForeignKey(Quartier, on_delete=models.CASCADE, related_name='avenues')
    nom = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        ordering = ['nom']

class Profession(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        ordering = ['nom']

class Nationalite(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        ordering = ['nom']

class ParametreMairie(models.Model):
    """Paramètres généraux de la mairie"""
    cle = models.CharField(max_length=100, unique=True)
    valeur = models.TextField(blank=True)
    fichier = models.FileField(upload_to='parametres/', blank=True, null=True)
    description = models.CharField(max_length=200, blank=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.cle
    
    class Meta:
        ordering = ['cle']