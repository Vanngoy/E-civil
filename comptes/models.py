from django.contrib.auth.models import AbstractUser
from django.db import models

class Agent(AbstractUser):
    """
    Modèle Agent - L'utilisateur principal de la mairie.
    """
    telephone = models.CharField(max_length=20, blank=True)
    photo_profil = models.ImageField(upload_to='profils/', blank=True, null=True)
    est_actif = models.BooleanField(default=True)
    est_superuser = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.username} - Agent Mairie"

    @property
    def nom_complet(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username

    def save(self, *args, **kwargs):
        self.username = (self.username or "").strip()
        self.is_active = self.is_active and self.est_actif
        self.is_superuser = self.is_superuser or self.est_superuser
        self.is_staff = self.is_staff or self.is_superuser
        super().save(*args, **kwargs)