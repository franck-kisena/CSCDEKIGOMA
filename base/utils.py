from django.core.exceptions import PermissionDenied
from functools import wraps
from .models import Permitions
from django.shortcuts import get_object_or_404,redirect,render



def make_class_decorator(nom_de_classe):
    def cours_decorator(nom_cours):
        def real_decorator(view_func):
            @wraps(view_func)
            def _wrapped_view(request, *args, **kwargs):
                if Permitions.objects.filter(professeur=request.user,classe__nom=nom_de_classe,cours__nom__icontains=nom_cours).exists():
                    return view_func(request, *args,**kwargs)
                return redirect('erreur_access')
            return _wrapped_view
        return real_decorator
    return cours_decorator


