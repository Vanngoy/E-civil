from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ParametreMairie
from .forms import FormulaireParametres
from comptes.decorators import agent_required

@login_required
@agent_required
def index(request):
    """Page des paramètres"""
    parametres = ParametreMairie.objects.all().order_by('cle')
    return render(request, 'parametres/index.html', {'parametres': parametres})

@login_required
@agent_required
def modifier_parametres(request):
    """Modification des paramètres"""
    if request.method == 'POST':
        form = FormulaireParametres(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Paramètres modifiés avec succès !')
            return redirect('parametres:index')
    else:
        form = FormulaireParametres()
    
    return render(request, 'parametres/modifier.html', {'form': form})