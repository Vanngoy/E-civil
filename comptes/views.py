from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import FormulaireConnexion, FormulaireAgent
from .models import Agent
from .decorators import agent_required

def connexion(request):
    """Page de connexion pour l'agent"""
    if request.user.is_authenticated:
        return redirect('actes:tableau_de_bord')

    if request.method == 'POST':
        form = FormulaireConnexion(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                if not user.is_active:
                    messages.error(request, 'Ce compte est désactivé.')
                else:
                    login(request, user)
                    messages.success(request, f'Bienvenue Agent {user.username} !')
                    return redirect('actes:tableau_de_bord')
            else:
                messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
        else:
            messages.error(request, 'Veuillez renseigner correctement les informations de connexion.')
    else:
        form = FormulaireConnexion()

    return render(request, 'comptes/login.html', {'form': form})

def deconnexion(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('comptes:connexion')

@login_required
def profil(request):
    """Profil de l'agent"""
    return render(request, 'comptes/profil.html', {'agent': request.user})

@login_required
@agent_required
def creer_agent(request):
    """Création d'un nouvel agent (seulement pour les agents existants)"""
    if request.method == 'POST':
        form = FormulaireAgent(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Agent {user.username} créé avec succès !')
            return redirect('comptes:liste_agents')
    else:
        form = FormulaireAgent()
    return render(request, 'comptes/creer_agent.html', {'form': form})

@login_required
@agent_required
def liste_agents(request):
    """Liste des agents"""
    agents = Agent.objects.all().order_by('-date_joined')
    return render(request, 'comptes/liste_agents.html', {'agents': agents})