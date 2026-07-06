from django.urls import path
from . import views

app_name = 'citoyens'

urlpatterns = [
    path('', views.liste_citoyens, name='liste'),
    path('ajouter/', views.ajouter_citoyen, name='ajouter'),
    path('<int:pk>/', views.detail_citoyen, name='detail'),
    path('<int:pk>/modifier/', views.modifier_citoyen, name='modifier'),
    path('<int:pk>/supprimer/', views.supprimer_citoyen, name='supprimer'),
]