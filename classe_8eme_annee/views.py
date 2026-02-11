from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.contrib import messages
from datetime import datetime
from django.http import HttpResponse
from reportlab.platypus import ( SimpleDocTemplate, Table, TableStyle,Paragraph, Spacer)
from reportlab.lib.pagesizes import A4,landscape
from io import BytesIO
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from base.decorators import seul_le_titulaire_de
from classe_8eme_annee.decorators import check_access
from base.models import Ajouter_les_notes,Classe,Periode,Semestre,Ajouter_les_notes_pour_examens,Tous_les_eleves
from classe_8eme_annee.forms import (Ajouter_notes_religion_8emeForm_pour_examens,Ajouter_notes_science_physique_8emeForm_pour_examens,Ajouter_notes_statistique_8emeForm_pour_examens,Ajouter_notes_technologie_8emeForm_pour_examens,Ajouter_notes_zoologie_8emeForm_pour_examens,Ajouter_notes_geometrie_8emeForm_pour_examens,Ajouter_notes_histoire_8emeForm_pour_examens,Ajouter_notes_botanique_8emeForm_pour_examens,Ajouter_notes_dessin_8emeForm_pour_examens,Ajouter_notes_e_c_m_8emeForm_pour_examens,Ajouter_notes_e_v_8emeForm_pour_examens,Ajouter_notes_arthmetique_8emeForm_pour_examens,Ajouter_notes_anglais_8emeForm_pour_examens,Ajouter_notes_anatomie_8emeForm_pour_examens,modifie_notes_d_un_eleve_8emeForm_pour_examen,Ajouter_notes_algebre_8emeForm_pour_examens,Ajouter_notes_algebre_8emeForm,modifie_notes_d_un_eleve_8emeForm,Ajouter_notes_anatomie_8emeForm,Ajouter_notes_anglais_8emeForm,Ajouter_notes_arthmetique_8emeForm,Ajouter_notes_botanique_8emeForm,Ajouter_notes_dessin_8emeForm,Ajouter_notes_e_c_m_8emeForm,Ajouter_notes_e_v_8emeForm,Ajouter_notes_science_physique_8emeForm,
                    Ajouter_notes_informatique_8emeForm_pour_examens,Ajouter_notes_musique_8emeForm_pour_examens,Ajouter_notes_education_physique_8emeForm_pour_examens,Ajouter_notes_francais_8emeForm_pour_examens,Ajouter_notes_geographie_8emeForm_pour_examens,Ajouter_notes_statistique_8emeForm,Ajouter_notes_technologie_8emeForm,Ajouter_notes_zoologie_8emeForm,Ajouter_notes_education_physique_8emeForm,Ajouter_notes_francais_8emeForm,Ajouter_notes_geographie_8emeForm,Ajouter_notes_geometrie_8emeForm,Ajouter_notes_histoire_8emeForm,Ajouter_notes_informatique_8emeForm,Ajouter_notes_musique_8emeForm,Ajouter_notes_religion_8emeForm,)



# Create your views here.
###          <----------------------------------------------------------------------------------->
###                            <------------    VUE POUR LES NOTES DES PERIODES   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre")
@login_required
def algebre_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="algebre",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/algebre.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("anatomie")
@login_required
def anatomie_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="anatomie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/anatomie.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("anglais")
@login_required
def anglais_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="anglais",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/anglais.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist :
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("arthmetique")
@login_required
def arthmetique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="arthmetique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/arthmetique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("botanique")
@login_required    
def botanique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="botanique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/botanique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("dessin")
@login_required
def dessin_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="dessin",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/dessin.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education civique et morale")
@login_required
def e_c_m_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="education civique et morale",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/e_c_m.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education à la vie")
@login_required
def e_v_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="education à la vie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/e_v.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education physique")
@login_required
def education_physique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="education physique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/education_physique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("français")
@login_required
def francais_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="français",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/francais.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("geographie")
@login_required
def geographie_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="geographie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/geographie.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("geometrie")
@login_required
def geometrie_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="geometrie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/geometrie.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("histoire")
@login_required
def histoire_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="histoire",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/histoire.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("informatique")
@login_required
def informatique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="informatique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/informatique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("musique")
@login_required
def musique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="musique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/musique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("religion")
@login_required
def religion_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="religion",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/religion.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("science physique")
@login_required
def science_physique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="science physique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/science_physique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("statistique")
@login_required
def statistique_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="statistique",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/statistique.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("technologie")
@login_required
def technologie_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="technologie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/technologie.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("zoologie")
@login_required
def zoologie_8emenotes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes.objects.filter(cours__nom="zoologie",eleve__classe=classe_8eme_annee,periode__active=True)
        return render(request,'notes/8eme_annee/notes_periodes/zoologie.html', context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')
    

###          <----------------------------------------------------------------------------------->
###                            <------------    VUE POUR LES NOTES DES EXAMENS   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre")
@login_required
def algebre_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="algebre",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/algebre.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("anatomie")
@login_required
def anatomie_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="anatomie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/anatomie.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("anglais")
@login_required
def anglais_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="anglais",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/anglais.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist :
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("arthmetique")
@login_required
def arthmetique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="arthmetique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/arthmetique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("botanique")
@login_required    
def botanique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="botanique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/botanique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("dessin")
@login_required
def dessin_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="dessin",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/dessin.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education civique et morale")
@login_required
def e_c__m_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="education civique et morale",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/e_c_m.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education à la vie")
@login_required
def e_v_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="education à la vie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/e_v.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education physique")
@login_required
def education_physique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="education physique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/education_physique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("français")
@login_required
def francais_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="français",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/francais.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("geographie")
@login_required
def geographie_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="geographie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/geographie.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("geometrie")
@login_required
def geometrie_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="geometrie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/geometrie.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("histoire")
@login_required
def histoire_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="histoire",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/histoire.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("informatique")
@login_required
def informatique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="informatique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/informatique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("musique")
@login_required
def musique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="musique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/musique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("religion")
@login_required
def religion_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="religion",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/religion.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("science physique")
@login_required
def science_physique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="science physique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/science_physique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("statistique")
@login_required
def statistique_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="statistique",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/statistique.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("technologie")
@login_required
def technologie_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="technologie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/technologie.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("zoologie")
@login_required
def zoologie_8emenotes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Classe.objects.get(nom="8eme annee")
        notes = Ajouter_les_notes_pour_examens.objects.filter(cours__nom="zoologie",eleve__classe=classe_8eme_annee,semestre__active=True)
        return render(request,'notes/8eme_annee/notes_examens/zoologie.html', context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request, 'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')
    


###          <----------------------------------------------------------------------------------->
###              <------------    VUE POUR LES FORMULAIRES D'AJOUER ET MODIFIER   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre")
@login_required
def ajouter_notes_algebre_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_algebre_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('algebre_8emenotes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('algebre_8emenotes_periodes')
    else :
        form = Ajouter_notes_algebre_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html', context={'form':form})

@check_access("algebre")
@login_required    
def modifie_notes_de_eleve_algebre_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id, cours__nom="algebre",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('algebre_8emenotes_periodes')
    else :
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html',context={'form':form})

@check_access("anatomie")
@login_required
def ajouter_notes_anatomie_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_anatomie_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anatomie_8emenotes_periodes')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anatomie_8emenotes_periodes')
    else:
        form = Ajouter_notes_anatomie_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("anatomie")
@login_required
def modifie_notes_de_eleve_anatomie_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="anatomie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anatomie_8emenotes_periodes')
    else :
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html',context={'form':form})

@check_access("anglais")
@login_required
def ajouter_notes_anglais_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_8emenotes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_8emenotes_periodes')
    else :
        form = Ajouter_notes_anglais_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("anglais")
@login_required
def modifie_notes_de_eleve_anglais_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="anglais",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_8emenotes_periodes')
    else :
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html',context={'form':form})

@check_access("arthmetique")
@login_required
def ajouter_notes_arthmetique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_arthmetique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('arthmetique_8emenotes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('arthmetique_8emenotes_periodes')
    else :
        form = Ajouter_notes_arthmetique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("arthmetique")
@login_required
def modifie_notes_de_eleve_arthmetique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="arthmetique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('arthmetique_8emenotes_periodes')
    else :
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html',context={'form':form})

@check_access("botanique")
@login_required
def ajouter_notes_botanique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_botanique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('botanique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('botanique_8emenotes_periodes')
    else:
        form = Ajouter_notes_botanique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("botanique")
@login_required
def modifie_notes_botanique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="botanique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('botanique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("dessin")
@login_required
def ajouter_notes_dessin_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_dessin_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('dessin_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('dessin_8emenotes_periodes')
    else:
        form = Ajouter_notes_dessin_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("dessin")
@login_required
def modifie_notes_dessin_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="dessin",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('dessin_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education civique et morale")
@login_required
def ajouter_notes_e_c_m_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_8emenotes_periodes')
    else:
        form = Ajouter_notes_e_c_m_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education civique et morale")
@login_required
def modifie_notes_e_c_m_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education civique et morale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education à la vie")
@login_required
def ajouter_notes_e_v_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_8emenotes_periodes')
    else:
        form = Ajouter_notes_e_v_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education à la vie")
@login_required
def modifie_notes_e_v_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education à la vie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education physique")
@login_required
def ajouter_notes_education_physique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_8emenotes_periodes')
    else:
        form = Ajouter_notes_education_physique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education physique")
@login_required
def modifie_notes_education_physique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education physique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("français")
@login_required
def ajouter_notes_francais_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_8emenotes_periodes')
    else:
        form = Ajouter_notes_francais_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("français")
@login_required
def modifie_notes_francais_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="français",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geographie")
@login_required
def ajouter_notes_geographie_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_geographie_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geographie_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geographie_8emenotes_periodes')
    else:
        form = Ajouter_notes_geographie_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("geographie")
@login_required
def modifie_notes_geographie_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="geographie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geographie_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geometrie")
@login_required
def ajouter_notes_geometrie_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_geometrie_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geometrie_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geometrie_8emenotes_periodes')
    else:
        form = Ajouter_notes_geometrie_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("geometrie")
@login_required
def modifie_notes_geometrie_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="geometrie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geometrie_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("histoire")
@login_required
def ajouter_notes_histoire_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_histoire_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('histoire_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('histoire_8emenotes_periodes')
    else:
        form = Ajouter_notes_histoire_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("histoire")
@login_required
def modifie_notes_histoire_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="histoire",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('histoire_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("informatique")
@login_required
def ajouter_notes_informatique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_8emenotes_periodes')
    else:
        form = Ajouter_notes_informatique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("informatique")
@login_required
def modifie_notes_informatique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="informatique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("musique")
@login_required
def ajouter_notes_musique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_musique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('musique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('musique_8emenotes_periodes')
    else:
        form = Ajouter_notes_musique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("musique")
@login_required
def modifie_notes_musique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="musique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('musique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("religion")
@login_required
def ajouter_notes_religion_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_8emeForm(request.POST)
        if form.is_valid():
            
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
                return redirect('religion_8emenotes_periodes')
    else:
        form = Ajouter_notes_religion_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("religion")
@login_required
def modifie_notes_religion_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="religion",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("science physique")
@login_required
def ajouter_notes_science_physique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_science_physique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('science_physique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('science_physique_8emenotes_periodes')
    else:
        form = Ajouter_notes_science_physique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("science physique")
@login_required
def modifie_notes_science_physique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="science physique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('science_physique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("statistique")
@login_required
def ajouter_notes_statistique_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_statistique_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('statistique_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('statistique_8emenotes_periodes')
    else:
        form = Ajouter_notes_statistique_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("statistique")
@login_required
def modifie_notes_statistique_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="statistique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('statistique_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("technologie")
@login_required
def ajouter_notes_technologie_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_technologie_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('technologie_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('technologie_8emenotes_periodes')
    else:
        form = Ajouter_notes_technologie_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("technologie")
@login_required
def modifie_notes_technologie_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="technologie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('technologie_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("zoologie")
@login_required
def ajouter_notes_zoologie_8eme_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_zoologie_8emeForm(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('zoologie_8emenotes_periodes')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('zoologie_8emenotes_periodes')
    else:
        form = Ajouter_notes_zoologie_8emeForm()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("zoologie")
@login_required
def modifie_notes_zoologie_8eme_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="zoologie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('zoologie_8emenotes_periodes')
    else:
        form = modifie_notes_d_un_eleve_8emeForm(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})
    
###<=======================================================================================================================>
###                      <--------- FORMULAIRE POUR AJOUTER LE NOTES DES EXAMENS -------->
###<=======================================================================================================================>

@check_access("algebre")
@login_required
def ajouter_notes_algebre_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_algebre_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('algebre_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('algebre_8emenotes_examens')
    else:
        form = Ajouter_notes_algebre_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("algebre")
@login_required
def modifie_notes_algebre_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="algebre",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('algebre_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("anatomie")
@login_required
def ajouter_notes_anatomie_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_anatomie_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anatomie_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anatomie_8emenotes_examens')
    else:
        form = Ajouter_notes_anatomie_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("anatomie")
@login_required
def modifie_notes_anatomie_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="anatomie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anatomie_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("anglais")
@login_required
def ajouter_notes_anglais_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_8emenotes_examens')
    else:
        form = Ajouter_notes_anglais_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("anglais")
@login_required
def modifie_notes_anglais_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="anglais",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("arthmetique")
@login_required
def ajouter_notes_arthmetique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_arthmetique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('arthmetique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('arthmetique_8emenotes_examens')
    else:
        form = Ajouter_notes_arthmetique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("arthmetique")
@login_required
def modifie_notes_arthmetique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="arthmetique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('arthmetique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("botanique")
@login_required
def ajouter_notes_botanique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_botanique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('botanique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('botanique_8emenotes_examens')
    else:
        form = Ajouter_notes_botanique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("botanique")
@login_required
def modifie_notes_botanique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="botanique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('botanique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("dessin")
@login_required
def ajouter_notes_dessin_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_dessin_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('dessin_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('dessin_8emenotes_examens')
    else:
        form = Ajouter_notes_dessin_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("dessin")
@login_required
def modifie_notes_dessin_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="dessin",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('dessin_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education civique et morale")
@login_required
def ajouter_notes_e_c_m_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_8emenotes_examens')
    else:
        form = Ajouter_notes_e_c_m_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education civique et morale")
@login_required
def modifie_notes_e_c_m_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="education civique et morale",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education à la vie")
@login_required
def ajouter_notes_e_v_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_8emenotes_examens')
    else:
        form = Ajouter_notes_e_v_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education à la vie")
@login_required
def modifie_notes_e_v_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="education à la vie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education physique")
@login_required
def ajouter_notes_education_physique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_8emenotes_examens')
    else:
        form = Ajouter_notes_education_physique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("education physique")
@login_required
def modifie_notes_education_physique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="education physique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("français")
@login_required
def ajouter_notes_francais_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_8emenotes_examens')
    else:
        form = Ajouter_notes_francais_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("français")
@login_required
def modifie_notes_francais_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="français",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geographie")
@login_required
def ajouter_notes_geographie_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_geographie_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geographie_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geographie_8emenotes_examens')
    else:
        form = Ajouter_notes_geographie_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("geographie")
@login_required
def modifie_notes_geographie_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="geographie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geographie_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geometrie")
@login_required
def ajouter_notes_geometrie_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_geometrie_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geometrie_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geometrie_8emenotes_examens')
    else:
        form = Ajouter_notes_geometrie_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("geometrie")
@login_required
def modifie_notes_geometrie_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="geometrie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geometrie_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("histoire")
@login_required
def ajouter_notes_histoire_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_histoire_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('histoire_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('histoire_8emenotes_examens')
    else:
        form = Ajouter_notes_histoire_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("histoire")
@login_required
def modifie_notes_histoire_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="histoire",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('histoire_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("informatique")
@login_required
def ajouter_notes_informatique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_8emenotes_examens')
    else:
        form = Ajouter_notes_informatique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("informatique")
@login_required
def modifie_notes_informatique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="informatique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("musique")
@login_required
def ajouter_notes_musique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_musique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('musique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('musique_8emenotes_examens')
    else:
        form = Ajouter_notes_musique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("musique")
@login_required
def modifie_notes_musique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="musique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('musique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("religion")
@login_required
def ajouter_notes_religion_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('religion_8emenotes_examens')
    else:
        form = Ajouter_notes_religion_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("religion")
@login_required
def modifie_notes_religion_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="religion",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("science physique")
@login_required
def ajouter_notes_science_physique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_science_physique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('science_physique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('science_physique_8emenotes_examens')
    else:
        form = Ajouter_notes_science_physique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("science physique")
@login_required
def modifie_notes_science_physique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="science physique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('science_physique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("statistique")
@login_required
def ajouter_notes_statistique_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_statistique_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('statistique_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('statistique_8emenotes_examens')
    else:
        form = Ajouter_notes_statistique_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("statistique")
@login_required
def modifie_notes_statistique_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="statistique",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('statistique_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("technologie")
@login_required
def ajouter_notes_technologie_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_technologie_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('technologie_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('technologie_8emenotes_examens')
    else:
        form = Ajouter_notes_technologie_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("technologie")
@login_required
def modifie_notes_technologie_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="technologie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('technologie_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})

@check_access("zoologie")
@login_required
def ajouter_notes_zoologie_8eme_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_zoologie_8emeForm_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('zoologie_8emenotes_examens')
            else:
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('zoologie_8emenotes_examens')
    else:
        form = Ajouter_notes_zoologie_8emeForm_pour_examens()
    return render(request, 'notes/8eme_annee/formulaires_8eme/ajouter_note.html',context={'form':form})

@check_access("zoologie")
@login_required
def modifie_notes_zoologie_8eme_pour_examens(request, eleve_id):
    notes = Ajouter_les_notes_pour_examens.objects.get(eleve_id=eleve_id,cours__nom="zoologie",semestre__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('zoologie_8emenotes_examens')
    else:
        form = modifie_notes_d_un_eleve_8emeForm_pour_examen(instance=notes)
    return render(request, 'notes/8eme_annee/formulaires_8eme/modifie_notes_de_eleve.html', context={'form':form})


###          <----------------------------------------------------------------------------------->
###                   <------------    VUE POUR CALCULER LA TOTALITER DE NOTES   ---------->        
###          <------------------------------------------------------------------------------------>

@seul_le_titulaire_de("8eme annee")
@login_required
def calcule_des_notes_des_periodes_8eme(request):
    try :
        periode = Periode.objects.get(active=True)
        classe_7eme_annee = Tous_les_eleves.objects.filter(classe__nom='8eme annee',annee_scolaire__active=True)
        cours_cibler_mathes = ['algebre','arthmetique','geometrie','statistique']
        cours_cibler_s_v_t = ['anatomie','botanique','zoologie']
        cours_cibler_sc_phy_tech_tic = ['science physique','informatique','technologie']
        cours_cibler_langues = ['anglais','français']
        cours_cibler_uni_social_et_env = ['education à la vie','education civique et morale','geographie','histoire']
        cours_cibler_arts = ['dessin','musique']
        cours_cibler_dev_perso = ['education physique']
        cours_cibler = ['algebre','arthmetique','geometrie','statistique','anatomie','botanique','zoologie','science physique','informatique','technologie','anglais','français'
                        ,'education à la vie','education civique et morale','geographie','histoire','dessin','musique','education physique']
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules
        for eleve in classe_7eme_annee : #on utiliser la boucle for eleve in classe 7eme annee pour faire le calcul de notes eleve par eleve

            ##CALCUL DES NOTES POUR SOUS TOTAL DE MATHEMATIQUES .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_mathes,periode__active=True)#ici on recupere les notes des eleves des 7eme annee dans le cours cibler pour la periode qui est active
            total_notes_mathes = sum([n.total() for n in notes]) #on calcul la totaliter des tous les notes

            ##CALCUL DES NOTES POUR SOUS TOTAL DE S V T .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_s_v_t,periode__active=True)
            total_notes_s_v_t = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE SC PHY ,TECH ET TIC .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_sc_phy_tech_tic,periode__active=True)
            total_notes_sc_phy_tech_tic = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE LANGUES .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_langues,periode__active=True)
            total_notes_langues = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE UNIVERS SOCIAL ET ENV .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_uni_social_et_env,periode__active=True)
            total_notes_univers_social_et_env = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE ARTS .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_arts,periode__active=True)
            total_notes_arts = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE DEVELOPPEMENT PERSONNEL .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_dev_perso,periode__active=True)
            total_notes_dev_personnel = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR TOUTES LES COURS .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler,periode__active=True)
            total_notes = sum([n.total() for n in notes])

            ##CALCULE DES POURCENTAGES POUR TOUTES LES COURS .
            maxima_general = 380
            pourcentage = round((total_notes / maxima_general) * 100, 2) #deux chiffre après la virgule 
            print(f"{pourcentage} %")

            totaliter_des_notes.append({'eleve':eleve,'total_notes_mathes':total_notes_mathes,'pourcentage':pourcentage,'total_notes_s_v_t':total_notes_s_v_t,'total_notes_sc_phy_tech_tic':total_notes_sc_phy_tech_tic,'total_notes_dev_personnel':total_notes_dev_personnel,
                               'total_notes_langues':total_notes_langues,'total_notes':total_notes,'total_notes_univers_social_et_env':total_notes_univers_social_et_env,'total_notes_arts':total_notes_arts}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/8eme_annee/totaliter_des_notes_des_periodes.html', context={'totaliter_des_notes':totaliter_des_notes,'periode':periode})
    except Periode.DoesNotExist:
        return render(request,'base/errors/error_404_for_periodes.html')
    
@seul_le_titulaire_de("8eme annee")
@login_required
def calcule_des_notes_des_examens_8eme(request):
    try :
        semestre = Semestre.objects.get(active=True)
        classe_8eme_annee = Tous_les_eleves.objects.filter(classe__nom='8eme annee',annee_scolaire__active=True)
        cours_cibler_mathes = ['algebre','arthmetique','geometrie','statistique']
        cours_cibler_s_v_t = ['anatomie','botanique','zoologie']
        cours_cibler_sc_phy_tech_tic = ['science physique','informatique','technologie']
        cours_cibler_langues = ['anglais','français']
        cours_cibler_uni_social_et_env = ['education à la vie','education civique et morale','geographie','histoire']
        cours_cibler_arts = ['dessin','musique']
        cours_cibler_dev_perso = ['education physique']
        cours_cibler = ['algebre','arthmetique','geometrie','statistique','anatomie','botanique','zoologie','science physique','informatique','technologie','anglais','français'
                        ,'education à la vie','education civique et morale','geographie','histoire','dessin','musique','education physique']
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules
        for eleve in classe_8eme_annee : #on utiliser la boucle for eleve in classe 8eme annee pour faire le calcul de notes eleve par eleve

            ##CALCUL DES NOTES POUR SOUS TOTAL DE MATHEMATIQUES .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_mathes,semestre__active=True)#ici on recupere les notes des eleves des 7eme annee dans le cours cibler pour la periode qui est active
            total_notes_mathes = sum([n.note_de_eleve for n in notes]) #on calcul la totaliter des tous les notes

            ##CALCUL DES NOTES POUR SOUS TOTAL DE S V T .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_s_v_t,semestre__active=True)
            total_notes_s_v_t = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE SC PHY ,TECH ET TIC .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_sc_phy_tech_tic,semestre__active=True)
            total_notes_sc_phy_tech_tic = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE LANGUES .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_langues,semestre__active=True)
            total_notes_langues = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE UNIVERS SOCIAL ET ENV .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_uni_social_et_env,semestre__active=True)
            total_notes_univers_social_et_env = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE ARTS .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_arts,semestre__active=True)
            total_notes_arts = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL DE DEVELOPPEMENT PERSONNEL .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler_dev_perso,semestre__active=True)
            total_notes_dev_personnel = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR TOUTES LES COURS .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler,semestre__active=True)
            total_notes = sum([n.note_de_eleve for n in notes])

            ##CALCULE DES POURCENTAGES POUR TOUTES LES COURS .
            maxima_general = 760
            pourcentage = round((total_notes / maxima_general) * 100, 2) #deux chiffre après la virgule 
            print(f"{pourcentage} %")

            totaliter_des_notes.append({'eleve':eleve,'total_notes_mathes':total_notes_mathes,'pourcentage':pourcentage,'total_notes_s_v_t':total_notes_s_v_t,'total_notes_sc_phy_tech_tic':total_notes_sc_phy_tech_tic,'total_notes_dev_personnel':total_notes_dev_personnel,
                               'total_notes_langues':total_notes_langues,'total_notes':total_notes,'total_notes_univers_social_et_env':total_notes_univers_social_et_env,'total_notes_arts':total_notes_arts}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/8eme_annee/totaliter_des_notes_des_examens.html', context={'totaliter_des_notes':totaliter_des_notes,'semestre':semestre})
    except Semestre.DoesNotExist:
        return render(request,'base/errors/error_404_semestre.html')


###          <===================================================================================>
###                <=========    VUE POUR GENERER LES PDF POUR LES PERIODES    ==========>        
###          <===================================================================================>


def algebre_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="algebre 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Algèbre &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="algebre",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def anatomie_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anatomie 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Anatomie &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="anatomie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def anglais_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Anglais &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="anglais",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def arthmetique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="arthmetique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Arthmetique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="arthmetique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def botanique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="botanique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Botanique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="botanique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def dessin_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="dessin 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Dessin &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="dessin",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def e_c_m_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.C.M &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education civique et morale",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def e_v_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.v &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education à la vie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def education_physique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Education physique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education physique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def francais_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="français 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Français &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="français",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def geographie_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geographie 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géographie &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="geographie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def geometrie_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geometrie 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Geometrie &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="geometrie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def histoire_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="histoire 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Histoire &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="histoire",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def informatique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Informatique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="informatique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

# SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def musique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="musique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Musique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="musique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def religion_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Religion &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="religion",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def science_physique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="science physique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Science physique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="science physique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def statistique_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="statistique 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Statistique &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="statistique",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def technologie_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="technologie 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Technologie &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="technologie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def zoologie_8eme_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="zoologie 8eme notes pour periode.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    periode_active=Periode.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Zoologie &nbsp;&nbsp;&nbsp; "
        f"<b>Periode :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES NOTES",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Élève",
        "Interro 1", "Interro 2", "Interro 3", "Interro 4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="zoologie",periode__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.interro_1,
            n.interro_2,
            n.interro_3,
            n.interro_4,
            n.total(),
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response


###          <===================================================================================>
###                <=========    VUE POUR GENERER LES PDF POUR LES EXAMENS    ==========>        
###          <===================================================================================>


def algebre_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="algebre 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Algebre &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="algebre",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def anglais_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Anglais &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="anglais",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def anatomie_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anatomie 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Anatomie &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="anatomie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def arthmetique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="arthmetique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Arthmetique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="arthmetique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def arthmetique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="arthmetique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Arthmetique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="arthmetique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def botanique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="botanique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Botanique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="botanique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def dessin_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="dessin 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Dessin &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="dessin",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def e_c_m_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.C.M &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education civique et morale",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def e_v_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.V &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education à la vie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def education_physique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Education physique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="education physique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def francais_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="francais 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Français &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="français",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def geographie_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geographie 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géographie &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="geographie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def geometrie_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geometrie 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géometrie &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="geometrie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def histoire_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="histoire 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Histoire &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="histoire",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def informatique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Informatique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="informatique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def musique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="musique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Musique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="musique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def religion_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Religion &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="religion",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def science_physique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="science physique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Science physique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="science physique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def statistique_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="statistique 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Statistique &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="statistique",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def technologie_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="technologie 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Technologie &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="technologie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

    # SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response

def zoologie_8eme_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="zoologie 8eme notes pour examens.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# EN-TÊTE (classe / cours / date)
    semestre_active=Semestre.objects.get(active=True)
    elements.append(Paragraph(
        "<b>Classe :</b> 8ème année &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Zoologie &nbsp;&nbsp;&nbsp; "
        f"<b>Semestre :</b> {semestre_active}  &nbsp;&nbsp;&nbsp; "
        f"<b>Generer le :</b> {datetime.now().strftime('%d/%m/%Y')}",
        ParagraphStyle(
            name="header",
            alignment=1,
            fontSize=11
        )
    ))

    elements.append(Spacer(1, 30))

# TITRE
    elements.append(Paragraph(
        "LISTE DES ELEVES ET LEUR NOTES D'EXAMEN",
        ParagraphStyle(
            name="title",
            alignment=1,
            fontSize=15,
            fontName="Helvetica-Bold"
        )
    ))

    elements.append(Spacer(1, 15))

# ICI ON PEUT METTRE UNE MESSAGE OU TEXT
    #elements.append(Paragraph(
        #" ON PEUT METTRE N'IMPORT QUEL TEXT &nbsp;&nbsp;&nbsp; ",
        #ParagraphStyle(
            #name="header",
            #alignment=1,
            #fontSize=11
        #)
    #))
    #elements.append(Spacer(1, 9))

# TABLEAU
    data = [[
        "N°", "Noms des élèves","Note Examen"
    ]]

    try:
        semestre_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )
    les_eleves_8eme = Classe.objects.get(nom="8eme annee")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_8eme,cours__nom="zoologie",semestre__active=True)

    for i, n in enumerate(notes, start=1):
        eleve_nom = f"{n.eleve.nom} {n.eleve.postnom} {n.eleve.prenom}"

        data.append([
            i,
            eleve_nom,
            n.note_de_eleve,
        
        ])

    table = Table(
        data,
        colWidths=[
            1.5*cm, 7*cm,
            2.5*cm, 2.5*cm, 2.5*cm, 2.5*cm
        ],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 0.7, colors.black),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))

# SIGNATURE
    signature = Table(
        [[
            "Nom du Professeur",
            "",
            "Signature"
        ]],
        colWidths=[6*cm, 4*cm, 6*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('LINEABOVE', (0,0), (0,0), 1, colors.black),
        ('LINEABOVE', (2,0), (2,0), 1, colors.black),
    ]))

    elements.append(signature)

    pdf.build(elements)
    return response






def totaliter_des_notes_8eme_annee_pdf_periodes(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter des notes 8eme annee pdf periodes.pdf"'

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        leftMargin=20,
        rightMargin=20,
        topMargin=30,
        bottomMargin=30
    )

    elements = []
    styles = getSampleStyleSheet()

    # ===================== TITRE =====================
    titre_style = ParagraphStyle(
        name="Titre",
        alignment=TA_CENTER,
        fontSize=14,
        fontName="Helvetica-Bold",
        spaceAfter=15
    )

    periode = Periode.objects.get(active=True)

    elements.append(Paragraph(
        f"TOTALITÉ DES NOTES POUR LES PERIODES EN 8eme ANNÉE<br/>Période : {periode.nom} <br/>Générer :le {datetime.now().strftime('%d/%m/%Y')}",
        titre_style
    ))

    # ===================== ÉLÈVES =====================
    eleves = Tous_les_eleves.objects.filter(classe__nom='8eme annee',annee_scolaire__active=True)

    # ===================== COURS =====================
    mathes = ['algebre','arthmetique','geometrie','statistique']
    svt = ['anatomie','botanique','zoologie']
    sc_phy_tech_tic = ['science physique','informatique','technologie']
    langues = ['anglais','français']
    univers_social = ['education à la vie','education civique et morale','geographie','histoire']
    arts = ['dessin','musique']
    dev_perso = ['education physique']

    tous_les_cours = (mathes + svt + sc_phy_tech_tic + langues + univers_social + arts + dev_perso)

    # ===================== TABLE =====================
    data = [[
        "N°",
        "NOMS",
        "MATH",
        "SVT",
        "SC/PHY/TECH/TIC",
        "LANGUES",
        "UNIV. SOC & ENV",
        "ARTS",
        "DEV. PERSO",
        "TOTAL /380",
        "%"
    ]]

    i = 1
    for eleve in eleves:

        def total(cours):
            return sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours,periode__active=True))

        total_math = total(mathes)
        total_svt = total(svt)
        total_sc = total(sc_phy_tech_tic)
        total_lang = total(langues)
        total_univ = total(univers_social)
        total_arts = total(arts)
        total_dev = total(dev_perso)
        total_general = total(tous_les_cours)

        pourcentage = round((total_general / 380) * 100, 2)

        eleve_nom = Paragraph(
            f"{eleve.nom} {eleve.postnom} {eleve.prenom}",
            styles["Normal"]
        )

        data.append([
            i,
            eleve_nom,
            total_math,
            total_svt,
            total_sc,
            total_lang,
            total_univ,
            total_arts,
            total_dev,
            total_general,
            f"{pourcentage} %"
        ])

        i += 1

    table = Table(
        data,
        repeatRows=1,
        colWidths=[35, 250, 55, 55, 80, 60, 85, 60, 70, 45]
    )

    table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#E6E6E6")),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (1,1), (1,-1), 6),
        ('RIGHTPADDING', (1,1), (1,-1), 6),
    ]))

    elements.append(table)

    # ===================== SIGNATURE =====================
    elements.append(Spacer(1, 40))

    signature = Table([
        ["Titulaire", "", "Directeur"],
        ["Signature :", "", "Signature :"],
        ["____________________", "", "____________________"],
    ], colWidths=[250, 150, 250])

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
    ]))

    elements.append(signature)

    # ===================== BUILD =====================
    doc.build(elements)

    response.write(buffer.getvalue())
    buffer.close()

    return response



def totaliter_des_notes_8eme_annee_pdf_examens(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter des notes 8eme annee pdf examens.pdf"'

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        leftMargin=20,
        rightMargin=20,
        topMargin=30,
        bottomMargin=30
    )

    elements = []
    styles = getSampleStyleSheet()

    # ===================== TITRE =====================
    semestre = Semestre.objects.get(active=True)

    titre = ParagraphStyle(
        name="Titre",
        alignment=TA_CENTER,
        fontSize=14,
        fontName="Helvetica-Bold",
        spaceAfter=15
    )

    elements.append(Paragraph(
        f"TOTALITÉ DES NOTES D'EXAMENS EN 8eme ANNÉE<br/>"
        f"Semestre : {semestre.nom} | Générer :le {datetime.now().strftime('%d/%m/%Y')}",
        titre
    ))

    # ===================== ÉLÈVES =====================
    eleves = Tous_les_eleves.objects.filter(classe__nom='8eme annee',annee_scolaire__active=True)

    # ===================== GROUPES DE COURS =====================
    mathes = ['algebre','arthmetique','geometrie','statistique']
    svt = ['anatomie','botanique','zoologie']
    sc_phy_tech_tic = ['science physique','informatique','technologie']
    langues = ['anglais','français']
    univers_social = ['education à la vie','education civique et morale','geographie','histoire']
    arts = ['dessin','musique']
    dev_perso = ['education physique']

    tous_les_cours = (mathes + svt + sc_phy_tech_tic + langues + univers_social + arts + dev_perso)

    # ===================== TABLE =====================
    data = [[
        "N°",
        "NOMS",
        "MATH",
        "SVT",
        "SC/PHY/TECH/TIC",
        "LANGUES",
        "UNIV. SOC & ENV",
        "ARTS",
        "DEV. PERSO",
        "TOTAL /760",
        "%"
    ]]

    i = 1

    for eleve in eleves:

        def total(cours):
            return sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(
                eleve=eleve,cours__nom__in=cours,semestre__active=True))

        total_math = total(mathes)
        total_svt = total(svt)
        total_sc = total(sc_phy_tech_tic)
        total_lang = total(langues)
        total_univ = total(univers_social)
        total_arts = total(arts)
        total_dev = total(dev_perso)
        total_general = total(tous_les_cours)

        pourcentage = round((total_general / 760) * 100, 2)

        eleve_cellule = Paragraph(
            f"{eleve.nom} {eleve.postnom} {eleve.prenom}",
            styles["Normal"]
        )

        data.append([
            i,
            eleve_cellule,
            total_math,
            total_svt,
            total_sc,
            total_lang,
            total_univ,
            total_arts,
            total_dev,
            total_general,
            f"{pourcentage} %"
        ])

        i += 1

    table = Table(
        data,
        repeatRows=1,
        colWidths=[35, 260, 55, 55, 85, 60, 90, 60, 75, 45]
    )

    table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EAEAEA")),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (2,1), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (1,1), (1,-1), 6),
        ('RIGHTPADDING', (1,1), (1,-1), 6),
    ]))

    elements.append(table)

    # ===================== SIGNATURE =====================
    elements.append(Spacer(1, 40))

    signature = Table([
        ["Le Titulaire", "", "Le Directeur"],
        ["Signature :", "", "Signature :"],
        ["____________________", "", "____________________"],
    ], colWidths=[260, 150, 260])

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
    ]))

    elements.append(signature)

    # ===================== BUILD =====================
    doc.build(elements)

    response.write(buffer.getvalue())
    buffer.close()

    return response




