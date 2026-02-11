from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from .models import Permitions,CustomUser
from functools import wraps

##CET DECORATEUR VA VERIFIER SI l'UTILISATEUR QUI VEUT ENTRE DANS UN VUE Où IL Y A CET DECORATEUR ON VERIFIE SI CET UN COMPTABLE(SI CE OUI ALORS IL PEUT ENTRE DANS CETTE PAGE).
def seul_comptable(view_func):
    def _wrapped_view(request,*args, **kwargs):
        if Permitions.objects.filter(professeur=request.user,comptable=True).exists():
            return view_func(request, *args, **kwargs)
        return redirect('erreur_access_refuser')
    return _wrapped_view

##CET DECORATEUR VA VERIFIER SI l'UTILISATEUR QUI VEUT ENTRE DANS UN VUE Où IL Y A CET DECORATEUR ON VERIFIE SI IL EST CONNECTE ET SI IL EST PREFET(SI CE OUI ALORS IL PEUT ENTRE DANS CETTE PAGE).
def seul_prefet(view_func):
    def _wrapped_view(request,*args, **kwargs):
        if request.user.is_authenticated and request.user.profession == 'prefet':
            return view_func(request, *args, **kwargs)
        return redirect('erreur_access_refuser')
    return _wrapped_view

### ICI CETTE DECORATOR I PERMETRE DE VERIFIE SI L'UTLISATEUR A UNE PERMISSION DE VOIR LES TOTALITERS DE NOTES POUR UNE CLASSE SPECIFIQUE.
def seul_le_titulaire_de(nom_classe_autorisee):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args,**kwargs):
            ##ON VERIFIE SI L'UTILISATEUR A UNE PERMISSION DANS UNE CLASSE PRECISE .
            if not request.user.is_authenticated :
                raise PermissionDenied
            if Permitions.objects.filter(professeur=request.user,classe__nom=nom_classe_autorisee,titulaire=True).exists():
                return view_func(request, *args, **kwargs)
            return redirect('erreur_access_refuser')
        return _wrapped_view
    return decorator
    







