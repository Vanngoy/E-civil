from io import BytesIO
import os
from xhtml2pdf import pisa
from django.template.loader import render_to_string
from django.conf import settings


def _get_parametres():
    """Récupère les paramètres mairie et fichiers."""
    try:
        from parametres.models import ParametreMairie
    except ImportError:
        return {}, {}

    params = {}
    for cle in ['nom_mairie', 'ville', 'province', 'adresse', 'telephone']:
        try:
            params[cle] = ParametreMairie.objects.get(cle=cle).valeur
        except ParametreMairie.DoesNotExist:
            params[cle] = {
                'nom_mairie': "Hôtel de Ville de Lubumbashi",
                'ville': 'Lubumbashi',
                'province': 'Haut-Katanga',
                'adresse': 'Avenue Kimbangu, Lubumbashi, RDC',
                'telephone': '',
            }.get(cle, '')

    fichiers = {}
    for cle in ['logo_mairie', 'signature_bourgmestre', 'tampon_mairie']:
        try:
            obj = ParametreMairie.objects.get(cle=cle)
            if obj.fichier:
                path = obj.fichier.path
                fichiers[cle] = path if os.path.exists(path) else ''
            else:
                fichiers[cle] = ''
        except ParametreMairie.DoesNotExist:
            fichiers[cle] = ''

    return params, fichiers


def get_document_context(acte):
    """Contexte partagé pour affichage écran et PDF."""
    params, fichiers = _get_parametres()
    agent_nom = "Officier de l'État Civil"
    if getattr(acte, 'agent', None):
        agent_nom = acte.agent.get_full_name() or acte.agent.username

    return {
        'acte': acte,
        'agent_nom': agent_nom,
        'nom_mairie': params.get('nom_mairie', ''),
        'ville': params.get('ville', 'Lubumbashi'),
        'province': params.get('province', 'Haut-Katanga'),
        'adresse': params.get('adresse', ''),
        'telephone': params.get('telephone', ''),
        'logo': fichiers.get('logo_mairie', ''),
        'signature': fichiers.get('signature_bourgmestre', ''),
        'tampon': fichiers.get('tampon_mairie', ''),
    }


def _generer_pdf(template_name, acte):
    context = get_document_context(acte)
    context['pdf_mode'] = True
    html = render_to_string(template_name, context)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode('UTF-8')), result, encoding='UTF-8')
    if not pdf.err:
        return result.getvalue()
    return None


def generer_pdf_naissance(acte):
    return _generer_pdf('actes/naissance/pdf.html', acte)


def generer_pdf_residence(acte):
    return _generer_pdf('actes/residence/pdf.html', acte)


def generer_pdf_deces(acte):
    return _generer_pdf('actes/deces/pdf.html', acte)


def generer_pdf_mariage(acte):
    return _generer_pdf('actes/mariage/pdf.html', acte)
