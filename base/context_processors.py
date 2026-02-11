from .models import Annee_scolaire,Semestre,Periode,CustomUser


def annee_active(request):
    annee_active_obj = None
    try:
        annee_active_obj = Annee_scolaire.objects.get(active=True)
    except Exception:
        pass
    return {'ANNEE_ACTIVE':annee_active_obj}

def semestre(request):
    semestre_obj = None
    try:
        semestre_obj = Semestre.objects.get(active=True)
    except Exception:
        pass
    return {'SEMESTRE':semestre_obj}

def periode(request):
    periode_obj = None
    try:
        periode_obj = Periode.objects.get(active=True)
    except Exception:
        pass
    return {'PERIODE':periode_obj}

def profile(request):
    user = CustomUser.objects.filter()