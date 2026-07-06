from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib import messages

def agent_required(view_func):
    """Décorateur pour vérifier que l'utilisateur est un agent autorisé."""
    decorated_view = login_required(view_func)

    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('comptes:connexion')
        if not request.user.is_active:
            messages.error(request, 'Votre compte est désactivé.')
            return redirect('comptes:connexion')
        if not (request.user.is_staff or request.user.is_superuser):
            messages.error(request, 'Vous n\'avez pas les droits nécessaires.')
            return redirect('actes:tableau_de_bord')
        return view_func(request, *args, **kwargs)

    return wrapper