from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum
from django.http import HttpResponse
from django.utils import timezone
from datetime import datetime, timedelta
from django.db.models.functions import TruncMonth, TruncDate

from .models import ActeNaissance, ActeResidence, ActeDeces, ActeMariage
from .forms import (
    FormulaireNaissance, FormulaireResidence, 
    FormulaireDeces, FormulaireMariage
)
from citoyens.models import Citoyen
from comptes.decorators import agent_required
from django.urls import reverse
from .pdf_generator import get_document_context


def _render_detail_acte(request, acte, template_name, document_template, liste_name, imprimer_name):
    context = get_document_context(acte)
    context.update({
        'pdf_mode': False,
        'document_template': document_template,
        'retour_url': reverse(liste_name),
        'imprimer_url': reverse(imprimer_name, kwargs={'pk': acte.pk}),
        'pdf_url': reverse(imprimer_name, kwargs={'pk': acte.pk}) + '?download=1',
    })
    return render(request, template_name, context)


def _reponse_pdf(request, acte, generer_fn, prefix):
    pdf = generer_fn(acte)
    if not pdf:
        messages.error(request, 'Erreur lors de la génération du PDF.')
        return None
    disposition = 'attachment' if request.GET.get('download') else 'inline'
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'{disposition}; filename={prefix}_{acte.numero}.pdf'
    return response

# ============= TABLEAU DE BORD =============

@login_required
@agent_required
def tableau_de_bord(request):
    """Page d'accueil - Tableau de bord de l'agent"""
    aujourd_hui = timezone.now().date()
    semaine_derniere = aujourd_hui - timedelta(days=7)
    mois_dernier = aujourd_hui - timedelta(days=30)
    
    # Statistiques générales
    total_citoyens = Citoyen.objects.count()
    total_naissances = ActeNaissance.objects.count()
    total_residences = ActeResidence.objects.count()
    total_deces = ActeDeces.objects.count()
    total_mariages = ActeMariage.objects.count()
    
    # Actes aujourd'hui
    naissances_aujourdhui = ActeNaissance.objects.filter(date_creation__date=aujourd_hui).count()
    residences_aujourdhui = ActeResidence.objects.filter(date_creation__date=aujourd_hui).count()
    deces_aujourdhui = ActeDeces.objects.filter(date_creation__date=aujourd_hui).count()
    mariages_aujourdhui = ActeMariage.objects.filter(date_creation__date=aujourd_hui).count()
    
    # Actes cette semaine
    naissances_semaine = ActeNaissance.objects.filter(date_creation__date__gte=semaine_derniere).count()
    residences_semaine = ActeResidence.objects.filter(date_creation__date__gte=semaine_derniere).count()
    deces_semaine = ActeDeces.objects.filter(date_creation__date__gte=semaine_derniere).count()
    mariages_semaine = ActeMariage.objects.filter(date_creation__date__gte=semaine_derniere).count()
    
    # Derniers citoyens
    derniers_citoyens = Citoyen.objects.all().order_by('-date_enregistrement')[:10]
    
    # Derniers actes
    derniers_actes = []
    for naissance in ActeNaissance.objects.all().order_by('-date_creation')[:3]:
        derniers_actes.append({'type': 'Naissance', 'objet': naissance})
    for residence in ActeResidence.objects.all().order_by('-date_creation')[:3]:
        derniers_actes.append({'type': 'Résidence', 'objet': residence})
    for deces in ActeDeces.objects.all().order_by('-date_creation')[:3]:
        derniers_actes.append({'type': 'Décès', 'objet': deces})
    for mariage in ActeMariage.objects.all().order_by('-date_creation')[:3]:
        derniers_actes.append({'type': 'Mariage', 'objet': mariage})
    derniers_actes = sorted(derniers_actes, key=lambda x: x['objet'].date_creation, reverse=True)[:10]
    
    # Données pour graphiques
    naissances_par_mois = ActeNaissance.objects.annotate(
        mois=TruncMonth('date_creation')
    ).values('mois').annotate(count=Count('id')).order_by('-mois')[:12]
    
    context = {
        'total_citoyens': total_citoyens,
        'total_naissances': total_naissances,
        'total_residences': total_residences,
        'total_deces': total_deces,
        'total_mariages': total_mariages,
        'naissances_aujourdhui': naissances_aujourdhui,
        'residences_aujourdhui': residences_aujourdhui,
        'deces_aujourdhui': deces_aujourdhui,
        'mariages_aujourdhui': mariages_aujourdhui,
        'naissances_semaine': naissances_semaine,
        'residences_semaine': residences_semaine,
        'deces_semaine': deces_semaine,
        'mariages_semaine': mariages_semaine,
        'derniers_citoyens': derniers_citoyens,
        'derniers_actes': derniers_actes,
        'naissances_par_mois': naissances_par_mois,
    }
    return render(request, 'actes/tableau_de_bord.html', context)


# ============= ACTES DE NAISSANCE =============

@login_required
@agent_required
def liste_naissances(request):
    """Liste des actes de naissance"""
    queryset = ActeNaissance.objects.all().order_by('-date_creation')
    
    recherche = request.GET.get('recherche', '')
    if recherche:
        queryset = queryset.filter(
            Q(numero__icontains=recherche) |
            Q(nom__icontains=recherche) |
            Q(prenom__icontains=recherche) |
            Q(postnom__icontains=recherche)
        )
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    actes = paginator.get_page(page)
    
    context = {'actes': actes, 'recherche': recherche, 'total': queryset.count()}
    return render(request, 'actes/naissance/liste.html', context)

@login_required
@agent_required
def ajouter_naissance(request):
    """Ajout d'un acte de naissance"""
    if request.method == 'POST':
        form = FormulaireNaissance(request.POST)
        if form.is_valid():
            acte = form.save(commit=False)
            acte.agent = request.user
            
            # Récupérer les infos du citoyen
            citoyen_id = form.cleaned_data.get('citoyen')
            if citoyen_id:
                citoyen = get_object_or_404(Citoyen, id=citoyen_id.id)
                acte.nom = citoyen.nom
                acte.postnom = citoyen.postnom
                acte.prenom = citoyen.prenom
                acte.sexe = citoyen.sexe
                acte.date_naissance = citoyen.date_naissance
                acte.lieu_naissance = citoyen.lieu_naissance
                acte.nom_pere = citoyen.nom_pere
                acte.nom_mere = citoyen.nom_mere
            
            acte.save()
            messages.success(request, 'Acte de naissance créé avec succès !')
            return redirect('actes:detail_naissance', pk=acte.pk)
    else:
        form = FormulaireNaissance()
    
    context = {'form': form}
    return render(request, 'actes/naissance/ajouter.html', context)

@login_required
@agent_required
def detail_naissance(request, pk):
    """Détail d'un acte de naissance"""
    acte = get_object_or_404(ActeNaissance, pk=pk)
    return _render_detail_acte(
        request, acte, 'actes/naissance/detail.html',
        'actes/naissance/document_content.html',
        'actes:liste_naissances', 'actes:imprimer_naissance',
    )

@login_required
@agent_required
def imprimer_naissance(request, pk):
    """Impression d'un acte de naissance"""
    acte = get_object_or_404(ActeNaissance, pk=pk)
    from .pdf_generator import generer_pdf_naissance
    response = _reponse_pdf(request, acte, generer_pdf_naissance, 'naissance')
    if response is None:
        return redirect('actes:detail_naissance', pk=pk)
    return response


# ============= ACTES DE RÉSIDENCE =============

@login_required
@agent_required
def liste_residences(request):
    """Liste des attestations de résidence"""
    queryset = ActeResidence.objects.all().order_by('-date_creation')
    
    recherche = request.GET.get('recherche', '')
    if recherche:
        queryset = queryset.filter(
            Q(numero__icontains=recherche) |
            Q(nom__icontains=recherche) |
            Q(prenom__icontains=recherche)
        )
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    actes = paginator.get_page(page)
    
    context = {'actes': actes, 'recherche': recherche, 'total': queryset.count()}
    return render(request, 'actes/residence/liste.html', context)

@login_required
@agent_required
def ajouter_residence(request):
    """Ajout d'une attestation de résidence"""
    if request.method == 'POST':
        form = FormulaireResidence(request.POST)
        if form.is_valid():
            acte = form.save(commit=False)
            acte.agent = request.user
            
            citoyen = form.cleaned_data.get('citoyen')
            if citoyen:
                acte.nom = citoyen.nom
                acte.postnom = citoyen.postnom
                acte.prenom = citoyen.prenom
                acte.date_naissance = citoyen.date_naissance
                acte.lieu_naissance = citoyen.lieu_naissance
            
            acte.save()
            messages.success(request, 'Attestation de résidence créée avec succès !')
            return redirect('actes:detail_residence', pk=acte.pk)
    else:
        form = FormulaireResidence()
    
    context = {'form': form}
    return render(request, 'actes/residence/ajouter.html', context)

@login_required
@agent_required
def detail_residence(request, pk):
    """Détail d'une attestation de résidence"""
    acte = get_object_or_404(ActeResidence, pk=pk)
    return _render_detail_acte(
        request, acte, 'actes/residence/detail.html',
        'actes/residence/document_content.html',
        'actes:liste_residences', 'actes:imprimer_residence',
    )

@login_required
@agent_required
def imprimer_residence(request, pk):
    """Impression d'une attestation de résidence"""
    acte = get_object_or_404(ActeResidence, pk=pk)
    from .pdf_generator import generer_pdf_residence
    response = _reponse_pdf(request, acte, generer_pdf_residence, 'residence')
    if response is None:
        return redirect('actes:detail_residence', pk=pk)
    return response


# ============= ACTES DE DÉCÈS =============

@login_required
@agent_required
def liste_deces(request):
    """Liste des actes de décès"""
    queryset = ActeDeces.objects.all().order_by('-date_creation')
    
    recherche = request.GET.get('recherche', '')
    if recherche:
        queryset = queryset.filter(
            Q(numero__icontains=recherche) |
            Q(nom__icontains=recherche) |
            Q(prenom__icontains=recherche)
        )
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    actes = paginator.get_page(page)
    
    context = {'actes': actes, 'recherche': recherche, 'total': queryset.count()}
    return render(request, 'actes/deces/liste.html', context)

@login_required
@agent_required
def ajouter_deces(request):
    """Ajout d'un acte de décès"""
    if request.method == 'POST':
        form = FormulaireDeces(request.POST)
        if form.is_valid():
            acte = form.save(commit=False)
            acte.agent = request.user
            
            citoyen = form.cleaned_data.get('citoyen')
            if citoyen:
                acte.nom = citoyen.nom
                acte.postnom = citoyen.postnom
                acte.prenom = citoyen.prenom
                acte.sexe = citoyen.sexe
                acte.date_naissance = citoyen.date_naissance
                acte.lieu_naissance = citoyen.lieu_naissance
                acte.nom_pere = citoyen.nom_pere
                acte.nom_mere = citoyen.nom_mere
            
            acte.save()
            messages.success(request, 'Acte de décès créé avec succès !')
            return redirect('actes:detail_deces', pk=acte.pk)
    else:
        form = FormulaireDeces()
    
    context = {'form': form}
    return render(request, 'actes/deces/ajouter.html', context)

@login_required
@agent_required
def detail_deces(request, pk):
    """Détail d'un acte de décès"""
    acte = get_object_or_404(ActeDeces, pk=pk)
    return _render_detail_acte(
        request, acte, 'actes/deces/detail.html',
        'actes/deces/document_content.html',
        'actes:liste_deces', 'actes:imprimer_deces',
    )

@login_required
@agent_required
def imprimer_deces(request, pk):
    """Impression d'un acte de décès"""
    acte = get_object_or_404(ActeDeces, pk=pk)
    from .pdf_generator import generer_pdf_deces
    response = _reponse_pdf(request, acte, generer_pdf_deces, 'deces')
    if response is None:
        return redirect('actes:detail_deces', pk=pk)
    return response


# ============= ACTES DE MARIAGE =============

@login_required
@agent_required
def liste_mariages(request):
    """Liste des actes de mariage"""
    queryset = ActeMariage.objects.all().order_by('-date_creation')
    
    recherche = request.GET.get('recherche', '')
    if recherche:
        queryset = queryset.filter(
            Q(numero__icontains=recherche) |
            Q(epoux_nom__icontains=recherche) |
            Q(epouse_nom__icontains=recherche)
        )
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    actes = paginator.get_page(page)
    
    context = {'actes': actes, 'recherche': recherche, 'total': queryset.count()}
    return render(request, 'actes/mariage/liste.html', context)

@login_required
@agent_required
def ajouter_mariage(request):
    """Ajout d'un acte de mariage"""
    if request.method == 'POST':
        form = FormulaireMariage(request.POST)
        if form.is_valid():
            acte = form.save(commit=False)
            acte.agent = request.user
            
            epoux = form.cleaned_data.get('epoux')
            if epoux:
                acte.epoux_nom = epoux.nom
                acte.epoux_postnom = epoux.postnom
                acte.epoux_prenom = epoux.prenom
                acte.epoux_date_naissance = epoux.date_naissance
                acte.epoux_lieu_naissance = epoux.lieu_naissance
                acte.epoux_nom_pere = epoux.nom_pere
                acte.epoux_nom_mere = epoux.nom_mere
            
            epouse = form.cleaned_data.get('epouse')
            if epouse:
                acte.epouse_nom = epouse.nom
                acte.epouse_postnom = epouse.postnom
                acte.epouse_prenom = epouse.prenom
                acte.epouse_date_naissance = epouse.date_naissance
                acte.epouse_lieu_naissance = epouse.lieu_naissance
                acte.epouse_nom_pere = epouse.nom_pere
                acte.epouse_nom_mere = epouse.nom_mere
            
            acte.save()
            messages.success(request, 'Acte de mariage créé avec succès !')
            return redirect('actes:detail_mariage', pk=acte.pk)
    else:
        form = FormulaireMariage()
    
    context = {'form': form}
    return render(request, 'actes/mariage/ajouter.html', context)

@login_required
@agent_required
def detail_mariage(request, pk):
    """Détail d'un acte de mariage"""
    acte = get_object_or_404(ActeMariage, pk=pk)
    return _render_detail_acte(
        request, acte, 'actes/mariage/detail.html',
        'actes/mariage/document_content.html',
        'actes:liste_mariages', 'actes:imprimer_mariage',
    )

@login_required
@agent_required
def imprimer_mariage(request, pk):
    """Impression d'un acte de mariage"""
    acte = get_object_or_404(ActeMariage, pk=pk)
    from .pdf_generator import generer_pdf_mariage
    response = _reponse_pdf(request, acte, generer_pdf_mariage, 'mariage')
    if response is None:
        return redirect('actes:detail_mariage', pk=pk)
    return response