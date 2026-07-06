from django.urls import path
from . import views

app_name = 'parametres'

urlpatterns = [
    path('', views.index, name='index'),
    path('modifier/', views.modifier_parametres, name='modifier'),
]