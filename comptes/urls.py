from django.urls import path
from . import views

app_name = 'comptes'

urlpatterns = [
    path('connexion/', views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('profil/', views.profil, name='profil'),
    path('agents/', views.liste_agents, name='liste_agents'),
    path('agents/creer/', views.creer_agent, name='creer_agent'),
]