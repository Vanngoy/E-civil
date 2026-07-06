from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Agent

@admin.register(Agent)
class AgentAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    fieldsets = UserAdmin.fieldsets + (
        ('Informations supplémentaires', {'fields': ('telephone', 'photo_profil')}),
    )