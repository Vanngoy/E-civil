from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Citoyen
from .forms import FormulaireCitoyen
from comptes.decorators import agent_required

@login_required
@agent_required
def liste_citoyens(request):
    """Liste des citoyens"""
    queryset = Citoyen.objects.all().order_by('-date_enregistrement')
    
    # Recherche
    recherche = request.GET.get('recherche', '')
    if recherche:
        queryset = queryset.filter(
            Q(nom__icontains=recherche) |
            Q(postnom__icontains=recherche) |
            Q(prenom__icontains=recherche) |
            Q(numero_unique__icontains=recherche) |
            Q(telephone__icontains=recherche)
        )
    
    paginator = Paginator(queryset, 25)
    page = request.GET.get('page', 1)
    citoyens = paginator.get_page(page)
    
    context = {
        'citoyens': citoyens,
        'recherche': recherche,
        'total': queryset.count(),
    }
    return render(request, 'citoyens/liste.html', context)

@login_required
@agent_required
def ajouter_citoyen(request):
    """Ajout d'un citoyen"""
    if request.method == 'POST':
        form = FormulaireCitoyen(request.POST, request.FILES)
        if form.is_valid():
            citoyen = form.save(commit=False)
            citoyen.agent_enregistrement = request.user
            citoyen.save()
            messages.success(request, f'Citoyen {citoyen.nom_complet} enregistré avec succès !')
            return redirect('citoyens:detail', pk=citoyen.pk)
    else:
        form = FormulaireCitoyen()
    
    context = {'form': form}
    return render(request, 'citoyens/ajouter.html', context)

@login_required
@agent_required
def detail_citoyen(request, pk):
    """Détail d'un citoyen"""
    citoyen = get_object_or_404(Citoyen, pk=pk)
    context = {'citoyen': citoyen}
    return render(request, 'citoyens/detail.html', context)

@login_required
@agent_required
def modifier_citoyen(request, pk):
    """Modification d'un citoyen"""
    citoyen = get_object_or_404(Citoyen, pk=pk)
    
    if request.method == 'POST':
        form = FormulaireCitoyen(request.POST, request.FILES, instance=citoyen)
        if form.is_valid():
            form.save()
            messages.success(request, f'Citoyen {citoyen.nom_complet} modifié avec succès !')
            return redirect('citoyens:detail', pk=citoyen.pk)
    else:
        form = FormulaireCitoyen(instance=citoyen)
    
    context = {'form': form, 'citoyen': citoyen}
    return render(request, 'citoyens/modifier.html', context)

@login_required
@agent_required
def supprimer_citoyen(request, pk):
    """Suppression d'un citoyen"""
    citoyen = get_object_or_404(Citoyen, pk=pk)
    if request.method == 'POST':
        nom = citoyen.nom_complet
        citoyen.delete()
        messages.success(request, f'Citoyen {nom} supprimé avec succès !')
        return redirect('citoyens:liste')
    
    context = {'citoyen': citoyen}
    return render(request, 'citoyens/supprimer.html', context)