from .models import ParametreMairie

def parametres_site(request):
    """Context processor pour les paramètres du site"""
    context = {}
    
    # Paramètres texte
    parametres = ['nom_mairie', 'ville', 'province', 'adresse', 'telephone']
    for p in parametres:
        try:
            context[p] = ParametreMairie.objects.get(cle=p).valeur
        except:
            context[p] = ''
    
    # Fichiers
    fichiers = ['logo_mairie', 'signature_bourgmestre', 'tampon_mairie']
    for f in fichiers:
        try:
            obj = ParametreMairie.objects.get(cle=f)
            if obj.fichier:
                context[f] = obj.fichier.url
            else:
                context[f] = ''
        except:
            context[f] = ''
    
    return context