from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('actes:tableau_de_bord'), name='home'),
    path('comptes/', include('comptes.urls')),
    path('citoyens/', include('citoyens.urls')),
    path('actes/', include('actes.urls')),
    path('parametres/', include('parametres.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)