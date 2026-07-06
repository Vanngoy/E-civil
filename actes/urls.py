from django.urls import path
from . import views

app_name = 'actes'

urlpatterns = [
    # Tableau de bord
    path('', views.tableau_de_bord, name='tableau_de_bord'),
    
    # Naissances
    path('naissances/', views.liste_naissances, name='liste_naissances'),
    path('naissances/ajouter/', views.ajouter_naissance, name='ajouter_naissance'),
    path('naissances/<int:pk>/', views.detail_naissance, name='detail_naissance'),
    path('naissances/<int:pk>/imprimer/', views.imprimer_naissance, name='imprimer_naissance'),
    
    # Résidences
    path('residences/', views.liste_residences, name='liste_residences'),
    path('residences/ajouter/', views.ajouter_residence, name='ajouter_residence'),
    path('residences/<int:pk>/', views.detail_residence, name='detail_residence'),
    path('residences/<int:pk>/imprimer/', views.imprimer_residence, name='imprimer_residence'),
    
    # Décès
    path('deces/', views.liste_deces, name='liste_deces'),
    path('deces/ajouter/', views.ajouter_deces, name='ajouter_deces'),
    path('deces/<int:pk>/', views.detail_deces, name='detail_deces'),
    path('deces/<int:pk>/imprimer/', views.imprimer_deces, name='imprimer_deces'),
    
    # Mariages
    path('mariages/', views.liste_mariages, name='liste_mariages'),
    path('mariages/ajouter/', views.ajouter_mariage, name='ajouter_mariage'),
    path('mariages/<int:pk>/', views.detail_mariage, name='detail_mariage'),
    path('mariages/<int:pk>/imprimer/', views.imprimer_mariage, name='imprimer_mariage'),
]