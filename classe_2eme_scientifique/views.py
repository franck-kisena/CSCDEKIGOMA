from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from datetime import datetime
from django.http import HttpResponse
from reportlab.platypus import ( SimpleDocTemplate, Table, TableStyle,Paragraph, Spacer)
from reportlab.lib.pagesizes import A4,landscape
from io import BytesIO
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from django.contrib import messages
from base.decorators import seul_le_titulaire_de
from classe_2eme_scientifique.decorators import check_access
from base.models import Periode,Ajouter_les_notes,Classe,Tous_les_eleves,Ajouter_les_notes_pour_examens,Semestre
from .forms import (Ajouter_notes_dessin_scientifique_2eme_sc_Form,Ajouter_notes_e_v_2eme_sc_Form,Ajouter_notes_e_c_m_2eme_sc_Form,Ajouter_notes_chimie_2eme_sc_Form,Ajouter_notes_anglais_2eme_sc_Form,Ajouter_notes_francais_2eme_sc_Form,Ajouter_notes_geologie_2eme_sc_Form,Ajouter_notes_histoire_2eme_sc_Form,Ajouter_notes_physique_2eme_sc_Form,Ajouter_notes_religion_2eme_sc_Form,Ajouter_notes_geographie_2eme_sc_Form,
                    modifie_notes_d_un_eleve_2eme_sc_Form,Ajouter_notes_statistique_2eme_sc_Form,Ajouter_notes_informatique_2eme_sc_Form,Ajouter_notes_microbiologie_2eme_sc_Form,Ajouter_notes_biologie_generale_2eme_sc_Form,Ajouter_notes_algebre_et_analyse_2eme_sc_Form,Ajouter_notes_economie_politique_2eme_sc_Form,Ajouter_notes_education_physique_2eme_sc_Form,Ajouter_notes_geometrie_et_trigo_2eme_sc_Form,
                    Ajouter_notes_dessin_scientifique_2eme_sc_Form_pour_examens,Ajouter_notes_e_v_2eme_sc_Form_pour_examens,Ajouter_notes_e_c_m_2eme_sc_Form_pour_examens,Ajouter_notes_chimie_2eme_sc_Form_pour_examens,Ajouter_notes_anglais_2eme_sc_Form_pour_examens,Ajouter_notes_francais_2eme_sc_Form_pour_examens,Ajouter_notes_geologie_2eme_sc_Form_pour_examens,Ajouter_notes_histoire_2eme_sc_Form_pour_examens,
                    Ajouter_notes_physique_2eme_sc_Form_pour_examens,Ajouter_notes_religion_2eme_sc_Form_pour_examens,Ajouter_notes_geographie_2eme_sc_Form_pour_examens,modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens,Ajouter_notes_statistique_2eme_sc_Form_pour_examens,Ajouter_notes_informatique_2eme_sc_Form_pour_examens,Ajouter_notes_microbiologie_2eme_sc_Form_pour_examens,Ajouter_notes_biologie_generale_2eme_sc_Form_pour_examens,Ajouter_notes_algebre_et_analyse_2eme_sc_Form_pour_examens,Ajouter_notes_economie_politique_2eme_sc_Form_pour_examens,Ajouter_notes_education_physique_2eme_sc_Form_pour_examens,Ajouter_notes_geometrie_et_trigo_2eme_sc_Form_pour_examens)


# Create your views here.
###          <----------------------------------------------------------------------------------->
###                <------------    VUE POUR   AFFICHER LES NOTES DES PERIODES   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre et analyse")
@login_required
def algebre_et_analyse_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="algebre et analyse",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/algebre_et_analyse.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("geometrie et trigonometrie")
@login_required    
def geometrie_et_trigo_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geometrie et trigonometrie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/geometrie_et_trigo.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("dessin scientifique")
@login_required    
def dessin_scientifique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="dessin scientifique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/dessin_scientifique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("statistique")
@login_required      
def statistique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="statistique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/statistique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("biologie generale")
@login_required      
def biologie_generale_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="biologie generale",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/biologie_generale.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("microbiologie")
@login_required      
def microbiologie_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="microbiologie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/microbiologie.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("geologie")
@login_required      
def geologie_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geologie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/geologie.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("chimie")
@login_required      
def chimie_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="chimie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/chimie.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("physique")
@login_required      
def physique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="physique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/physique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("informatique")
@login_required      
def informatique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="informatique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/informatique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("anglais")
@login_required      
def anglais_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="anglais",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/anglais.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("français")
@login_required      
def francais_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="français",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/francais.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education civique et morale")
@login_required      
def e_c_m_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education civique et morale",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/e_c_m.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("geographie")
@login_required      
def geographie_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geographie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/geographie.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("histoire")
@login_required      
def histoire_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="histoire",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/histoire.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education à la vie")
@login_required     
def e_v_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education à la vie",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/e_v.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("economie politique")
@login_required     
def economie_politique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="economie politique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/economie_politique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("religion")
@login_required    
def religion_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="religion",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/religion.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education physique")
@login_required    
def education_physique_2eme_sc_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education physique",periode__active=True)
        return render(request,'notes/2eme_scientifique/notes_periodes/education_physique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')
    
###          <----------------------------------------------------------------------------------->
###                  <------------    VUE POUR AFFICHER LES NOTES DES EXAMENS   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre et analyse")
@login_required
def algebre_et_analyse_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="algebre et analyse",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/algebre_et_analyse.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("geometrie et trigonometrie")
@login_required    
def geometrie_et_trigo_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geometrie et trigonometrie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/geometrie_et_trigo.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("dessin scientifique")
@login_required    
def dessin_scientifique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="dessin scientifique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/dessin_scientifique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("statistique")
@login_required     
def statistique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="statistique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/statistique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("biologie generale")
@login_required     
def biologie_generale_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="biologie generale",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/biologie_generale.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("microbiologie")
@login_required     
def microbiologie_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="microbiologie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/microbiologie.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("geologie")
@login_required    
def geologie_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geologie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/geologie.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("chimie")
@login_required    
def chimie_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="chimie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/chimie.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("physique")
@login_required     
def physique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="physique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/physique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("informatique")
@login_required     
def informatique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="informatique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/informatique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("anglais")
@login_required    
def anglais_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="anglais",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/anglais.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("français")
@login_required    
def francais_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="français",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/francais.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education civique et morale")
@login_required    
def e_c_m_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education civique et morale",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/e_c_m.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("geographie")
@login_required    
def geographie_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="geographie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/geographie.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("histoire")
@login_required
def histoire_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="histoire",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/histoire.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education à la vie")
@login_required
def e_v_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education à la vie",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/e_v.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("economie politique")
@login_required    
def economie_politique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="economie politique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/economie_politique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("religion")
@login_required    
def religion_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="religion",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/religion.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education physique")
@login_required     
def education_physique_2eme_sc_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_2eme_sc = Classe.objects.get(nom="2eme annee SC")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_2eme_sc,cours__nom="education physique",semestre__active=True)
        return render(request,'notes/2eme_scientifique/notes_examens/education_physique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')
    

###          <----------------------------------------------------------------------------------->
###       <------------    VUE POUR LES FORMULAIRES D'AJOUTER ET MODIFIER NOTES DES PERIODES ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre et analyse")
@login_required  
def ajouter_notes_algebre_et_analyse_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_algebre_et_analyse_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('algebre_et_analyse_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('algebre_et_analyse_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_algebre_et_analyse_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("algebre et analyse")
@login_required  
def modifie_notes_de_eleve_algebre_et_analyse_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="algebre et analyse",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('algebre_et_analyse_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geometrie et trigonometrie")
@login_required
def ajouter_notes_geometrie_et_trigo_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_geometrie_et_trigo_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geometrie_et_trigo_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geometrie_et_trigo_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_geometrie_et_trigo_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geometrie et trigonometrie")
@login_required
def modifie_notes_de_eleve_geometrie_et_trigo_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="geometrie et trigonometrie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geometrie_et_trigo_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("dessin scientifique")
@login_required
def ajouter_notes_dessin_scientifique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_dessin_scientifique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('dessin_scientifique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('dessin_scientifique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_dessin_scientifique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("dessin scientifique")
@login_required
def modifie_notes_de_eleve_dessin_scientifique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="dessin scientifique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('dessin_scientifique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("statistique")
@login_required
def ajouter_notes_statistique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_statistique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('statistique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('statistique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_statistique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("statistique")
@login_required
def modifie_notes_de_eleve_statistique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="statistique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('statistique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("biologie generale")
@login_required
def ajouter_notes_biologie_generale_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_biologie_generale_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('biologie_generale_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('biologie_generale_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_biologie_generale_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("biologie generale")
@login_required
def modifie_notes_de_eleve_biologie_generale_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="biologie generale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('biologie_generale_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("microbiologie")
@login_required
def ajouter_notes_microbiologie_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_microbiologie_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('microbiologie_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('microbiologie_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_microbiologie_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("microbiologie")
@login_required
def modifie_notes_de_eleve_microbiologie_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="microbiologie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('microbiologie_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geologie")
@login_required
def ajouter_notes_geologie_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_geologie_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geologie_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geologie_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_geologie_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geologie")
@login_required
def modifie_notes_de_eleve_geologie_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="geologie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geologie_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("chimie")
@login_required
def ajouter_notes_chimie_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_chimie_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('chimie_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('chimie_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_chimie_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("chimie")
@login_required
def modifie_notes_de_eleve_chimie_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="chimie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('chimie_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("physique")
@login_required
def ajouter_notes_physique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_physique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('physique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('physique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_physique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("physique")
@login_required
def modifie_notes_de_eleve_physique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="physique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('physique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("informatique")
@login_required
def ajouter_notes_informatique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_informatique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("informatique")
@login_required
def modifie_notes_de_eleve_informatique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="informatique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("anglais")
@login_required
def ajouter_notes_anglais_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_anglais_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("anglais")
@login_required
def modifie_notes_de_eleve_anglais_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="anglais",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("français")
@login_required
def ajouter_notes_francais_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_francais_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("français")
@login_required
def modifie_notes_de_eleve_francais_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="français",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education civique et morale")
@login_required
def ajouter_notes_e_c_m_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_e_c_m_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education civique et morale")
@login_required
def modifie_notes_de_eleve_e_c_m_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education civique et morale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("geographie")
@login_required
def ajouter_notes_geographie_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_geographie_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geographie_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geographie_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_geographie_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geographie")
@login_required
def modifie_notes_de_eleve_geographie_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="geographie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geographie_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("histoire")
@login_required
def ajouter_notes_histoire_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_histoire_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('histoire_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('histoire_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_histoire_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("histoire")
@login_required
def modifie_notes_de_eleve_histoire_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="histoire",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('histoire_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education à la vie")
@login_required
def ajouter_notes_e_v_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_e_v_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education à la vie")
@login_required
def modifie_notes_de_eleve_e_v_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education à la vie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("economie politique")
@login_required
def ajouter_notes_economie_politique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_economie_politique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('economie_politique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('economie_politique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_economie_politique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("economie politique")
@login_required
def modifie_notes_de_eleve_economie_politique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="economie politique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('economie_politique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("religion")
@login_required
def ajouter_notes_religion_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('religion_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_religion_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("religion")
@login_required
def modifie_notes_de_eleve_religion_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="religion",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education physique")
@login_required
def ajouter_notes_education_physique_2eme_sc_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_2eme_sc_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_2eme_sc_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_2eme_sc_notes_periodes')
    else :
        form = Ajouter_notes_education_physique_2eme_sc_Form()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education physique")
@login_required
def modifie_notes_de_eleve_education_physique_2eme_sc_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education physique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_2eme_sc_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_2eme_sc_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form(instance=notes)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html', context={'form':form})


###          <----------------------------------------------------------------------------------->
###       <------------    VUE POUR LES FORMULAIRES D'AJOUTER ET MODIFIER NOTES LES EXAMENS ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("algebre et analyse")
@login_required
def ajouter_notes_algebre_et_analyse_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_algebre_et_analyse_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('algebre_et_analyse_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('algebre_et_analyse_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_algebre_et_analyse_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("algebre et analyse")
@login_required
def modifie_notes_de_eleve_algebre_et_analyse_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="algebre et analyse",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('algebre_et_analyse_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("geometrie et trigonometrie")
@login_required
def ajouter_notes_geometrie_et_trigo_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_geometrie_et_trigo_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geometrie_et_trigo_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geometrie_et_trigo_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_geometrie_et_trigo_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geometrie et trigonometrie")
@login_required
def modifie_notes_de_eleve_geometrie_et_trigo_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="geometrie et trigonometrie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geometrie_et_trigo_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("dessin scientifique")
@login_required
def ajouter_notes_dessin_scientifique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_dessin_scientifique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('dessin_scientifique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('dessin_scientifique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_dessin_scientifique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("dessin scientifique")
@login_required
def modifie_notes_de_eleve_dessin_scientifique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="dessin scientifique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('dessin_scientifique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("statistique")
@login_required
def ajouter_notes_statistique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_statistique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('statistique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('statistique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_statistique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("statistique")
@login_required
def modifie_notes_de_eleve_statistique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="statistique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('statistique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("biologie generale")
@login_required
def ajouter_notes_biologie_generale_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_biologie_generale_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('biologie_generale_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('biologie_generale_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_biologie_generale_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("biologie generale")
@login_required
def modifie_notes_de_eleve_biologie_generale_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="biologie generale",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('biologie_generale_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("microbiologie")
@login_required
def ajouter_notes_microbiologie_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_microbiologie_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('microbiologie_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('microbiologie_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_microbiologie_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("microbiologie")
@login_required
def modifie_notes_de_eleve_microbiologie_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="microbiologie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('microbiologie_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("geologie")
@login_required
def ajouter_notes_geologie_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_geologie_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geologie_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geologie_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_geologie_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geologie")
@login_required
def modifie_notes_de_eleve_geologie_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="geologie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geologie_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("chimie")
@login_required
def ajouter_notes_chimie_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_chimie_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('chimie_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('chimie_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_chimie_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("chimie")
@login_required
def modifie_notes_de_eleve_chimie_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="chimie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('chimie_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("physique")
@login_required
def ajouter_notes_physique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_physique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('physique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('physique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_physique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("physique")
@login_required
def modifie_notes_de_eleve_physique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="physique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('physique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("informatique")
@login_required
def ajouter_notes_informatique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_informatique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("informatique")
@login_required
def modifie_notes_de_eleve_informatique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="informatique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("anglais")
@login_required
def ajouter_notes_anglais_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_anglais_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("anglais")
@login_required
def modifie_notes_de_eleve_anglais_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="anglais",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("français")
@login_required
def ajouter_notes_francais_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_francais_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("français")
@login_required
def modifie_notes_de_eleve_francais_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="français",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education civique et morale")
@login_required
def ajouter_notes_e_c_m_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_e_c_m_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education civique et morale")
@login_required
def modifie_notes_de_eleve_e_c_m_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education civique et morale",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("geographie")
@login_required
def ajouter_notes_geographie_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_geographie_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('geographie_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('geographie_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_geographie_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("geographie")
@login_required
def modifie_notes_de_eleve_geographie_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="geographie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('geographie_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("histoire")
@login_required
def ajouter_notes_histoire_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_histoire_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('histoire_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('histoire_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_histoire_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("histoire")
@login_required
def modifie_notes_de_eleve_histoire_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="histoire",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('histoire_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education à la vie")
@login_required
def ajouter_notes_e_v_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_e_v_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education à la vie")
@login_required
def modifie_notes_de_eleve_e_v_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education à la vie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("economie politique")
@login_required
def ajouter_notes_economie_politique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_economie_politique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('economie_politique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('economie_politique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_economie_politique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("economie politique")
@login_required
def modifie_notes_de_eleve_economie_politique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="economie politique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('economie_politique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("religion")
@login_required
def ajouter_notes_religion_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('religion_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_religion_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("religion")
@login_required
def modifie_notes_de_eleve_religion_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="religion",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education physique")
@login_required
def ajouter_notes_education_physique_2eme_sc_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_2eme_sc_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_2eme_sc_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_2eme_sc_notes_examens')
    else :
        form = Ajouter_notes_education_physique_2eme_sc_Form_pour_examens()
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/ajouter_note.html', context={'form':form})

@check_access("education physique")
@login_required
def modifie_notes_de_eleve_education_physique_2eme_sc_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education physique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_2eme_sc_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_2eme_sc_Form_pour_examens(instance=note)
    return render(request, 'notes/2eme_scientifique/formulaires_2eme_sc/modifie_notes_de_eleve.html',context={'form':form})





@seul_le_titulaire_de("2eme annee SC")
@login_required
def calcule_des_notes_des_periodes_2eme_sc(request):
    try :
        periode = Periode.objects.get(active=True)
        classe_2eme_annee = Tous_les_eleves.objects.filter(classe__nom='2eme annee SC',annee_scolaire__active=True)
        cours_cibler_mathes = ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique']
        cours_cibler_s_v_t = ['biologie generale','microbiologie','geologie']
        cours_cibler_sc_phy_tech_tic = ['chimie','physique','informatique']
        cours_cibler_langues = ['anglais','français']
        cours_cibler_uni_social_et_env = ['education à la vie','education civique et morale','geographie','histoire','economie politique','religion']
        cours_cibler_dev_perso = ['education physique']
        cours_cibler = ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique','biologie generale','economie politique','microbiologie','geologie','chimie','physique','informatique'
                        ,'anglais','français','education à la vie','education civique et morale','geographie','histoire','religion','education physique']
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules

        #ON CALCULES LES NOTES .
        for eleve in classe_2eme_annee : #on utiliser la boucle for eleve in classe 7eme annee pour faire le calcul de notes eleve par eleve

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
                               'total_notes_langues':total_notes_langues,'total_notes':total_notes,'total_notes_univers_social_et_env':total_notes_univers_social_et_env}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/2eme_annee_sc/totaliter_des_notes_des_periodes.html', context={'totaliter_des_notes':totaliter_des_notes,'periode':periode})
    except Periode.DoesNotExist:
        return render(request,'base/errors/error_404_for_periodes.html')
    
@seul_le_titulaire_de("2eme annee SC")
@login_required
def calcule_des_notes_des_examens_2eme_sc(request):
    try :
        semestre = Semestre.objects.get(active=True)
        classe_2eme_annee = Tous_les_eleves.objects.filter(classe__nom='2eme annee SC',annee_scolaire__active=True)
        cours_cibler_mathes = ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique']
        cours_cibler_s_v_t = ['biologie generale','microbiologie','geologie']
        cours_cibler_sc_phy_tech_tic = ['chimie','physique','informatique']
        cours_cibler_langues = ['anglais','français']
        cours_cibler_uni_social_et_env = ['education à la vie','education civique et morale','geographie','histoire','economie politique','religion']
        cours_cibler_dev_perso = ['education physique']
        cours_cibler = ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique','biologie generale','economie politique','microbiologie','geologie','chimie','physique','informatique'
                        ,'anglais','français','education à la vie','education civique et morale','geographie','histoire','religion','education physique']
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules

        #ON CALCULES LES NOTES .
        for eleve in classe_2eme_annee : #on utiliser la boucle for eleve in classe 1ere annee pour faire le calcul de notes eleve par eleve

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
                               'total_notes_langues':total_notes_langues,'total_notes':total_notes,'total_notes_univers_social_et_env':total_notes_univers_social_et_env}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/2eme_annee_sc/totaliter_des_notes_des_examens.html', context={'totaliter_des_notes':totaliter_des_notes,'semestre':semestre})
    except Semestre.DoesNotExist:
        return render(request,'base/errors/error_404_semestre.html')
    

###          <===================================================================================>
###                <=========    VUE POUR GENERER LES PDF POUR LES PERIODES    ==========>        
###          <===================================================================================>


def algebre_et_analyse_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="algebre et analyse 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Algébre et analyse &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="algebre et analyse",periode__active=True)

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

def anglais_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Anglais &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="anglais",periode__active=True)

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

def biologie_generale_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="biologie generale 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Biologie generale &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="biologie generale",periode__active=True)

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

def chimie_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="chimie 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Chimie &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="chimie",periode__active=True)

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

def dessin_scientifique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="dessin scientifique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Dessin scientifique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="dessin scientifique",periode__active=True)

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

def e_c_m_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.C.M &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education civique et morale",periode__active=True)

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

def e_v_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> E.V &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education à la vie",periode__active=True)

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

def economie_politique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="economie politique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Economie politique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="economie politique",periode__active=True)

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

def education_physique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Education physique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education physique",periode__active=True)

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

def francais_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="français 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Français &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="français",periode__active=True)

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

def geographie_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geographie 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géographie &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geographie",periode__active=True)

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

def geologie_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geologie 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géologie &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geologie",periode__active=True)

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

def geometrie_et_trigo_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geometrie et trigo 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géometrie et Trigo &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geometrie et trigonometrie",periode__active=True)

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

def histoire_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="histoire 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Histoire &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="histoire",periode__active=True)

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

def informatique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Informatique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="informatique",periode__active=True)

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

def microbiologie_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="microbiologie 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Microbiologie &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="microbiologie",periode__active=True)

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

def physique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="physique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Physique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="physique",periode__active=True)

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

def religion_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> religion &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="religion",periode__active=True)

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

def statistique_2eme_sc_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="statistique 2eme SC notes pour periode.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Statistique &nbsp;&nbsp;&nbsp; "
        f"<b>Période :</b> {periode_active}  &nbsp;&nbsp;&nbsp; "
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
        "N°", "Noms des élèves",
        "Interro n°1", "Interro n°2", "Interro n°3", "Interro n°4","Total"
    ]]

    try:
        periode_active = Periode.objects.get(active=True)
    except Periode.DoesNotExist:
        return HttpResponse(
            "Aucune periode active pour le moment.",
            status=400
        )

    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="statistique",periode__active=True)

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


def algebre_et_analyse_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="algebre et analyse 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Algebre et Analyse &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="algebre et analyse",semestre__active=True)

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

def anglais_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="anglais",semestre__active=True)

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

def biologie_generale_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="biologie generale 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Biologie generale &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="biologie generale",semestre__active=True)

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

def chimie_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="chimie 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Chimie &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="chimie",semestre__active=True)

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

def dessin_scientifique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="dessin scientifique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Dessin scientifique &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="dessin scientifique",semestre__active=True)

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

def e_c_m_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education civique et morale",semestre__active=True)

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

def e_v_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education à la vie",semestre__active=True)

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

def economie_politique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="economie politique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Economie politique &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="economie politique",semestre__active=True)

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

def education_physique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="education physique",semestre__active=True)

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

def francais_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="français 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="français",semestre__active=True)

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

def geographie_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geographie 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geographie",semestre__active=True)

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

def geologie_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geologie 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géologie &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geologie",semestre__active=True)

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

def geometrie_et_trigo_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="geometrie et trigo 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Géometrie et trigo &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="geometrie et trigonometrie",semestre__active=True)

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

def histoire_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="histoire 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="histoire",semestre__active=True)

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

def informatique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="informatique",semestre__active=True)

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

def microbiologie_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="microbiologie 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Microbiologie &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="microbiologie",semestre__active=True)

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

def physique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="physique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Physique &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="physique",semestre__active=True)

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

def religion_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="religion",semestre__active=True)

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

def statistique_2eme_sc_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="statistique 2eme annee SC notes pour examens.pdf"'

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
        "<b>Classe :</b> 2eme année SC &nbsp;&nbsp;&nbsp; "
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
    les_eleves_2eme_sc = Classe.objects.get(nom="2eme annee SC")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_2eme_sc,cours__nom="statistique",semestre__active=True)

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





def totaliter_des_notes_2eme_annee_sc_pdf_periodes(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter des notes 2eme annee sc pdf periodes.pdf"'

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
        f"TOTALITÉ DES NOTES POUR LES PERIODES EN 2eme ANNÉE SC<br/>Période : {periode.nom} <br/>Générer :le {datetime.now().strftime('%d/%m/%Y')}",
        titre_style
    ))

    # ===================== ÉLÈVES =====================
    eleves = Tous_les_eleves.objects.filter(classe__nom='2eme annee SC',annee_scolaire__active=True)

    # ===================== COURS =====================
    mathes =  ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique']
    svt = ['biologie generale','microbiologie','geologie']
    sc_phy_tech_tic = ['chimie','physique','informatique']
    langues = ['anglais','français']
    univers_social = ['education à la vie','education civique et morale','geographie','histoire','economie politique','religion']
    dev_perso = ['education physique']

    tous_les_cours = (mathes + svt + sc_phy_tech_tic + langues + univers_social + dev_perso)

    # ===================== TABLE =====================
    data = [[
        "N°",
        "NOMS",
        "MATH",
        "SVT",
        "SC/PHY/TECH/TIC",
        "LANGUES",
        "UNIV. SOC & ENV",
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



def totaliter_des_notes_2eme_annee_sc_pdf_examens(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter des notes 2eme annee sc pdf examens.pdf"'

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
        f"TOTALITÉ DES NOTES D'EXAMENS EN 2eme ANNÉE SC<br/>"
        f"Semestre : {semestre.nom} | Générer :le {datetime.now().strftime('%d/%m/%Y')}",
        titre
    ))

    # ===================== ÉLÈVES =====================
    eleves = Tous_les_eleves.objects.filter(classe__nom='2eme annee SC',annee_scolaire__active=True)

    # ===================== GROUPES DE COURS =====================
    mathes =  ['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique']
    svt = ['biologie generale','microbiologie','geologie']
    sc_phy_tech_tic = ['chimie','physique','informatique']
    langues = ['anglais','français']
    univers_social = ['education à la vie','education civique et morale','geographie','histoire','economie politique','religion']
    dev_perso = ['education physique']

    tous_les_cours = (mathes + svt + sc_phy_tech_tic + langues + univers_social + dev_perso)

    # ===================== TABLE =====================
    data = [[
        "N°",
        "NOMS",
        "MATH",
        "SVT",
        "SC/PHY/TECH/TIC",
        "LANGUES",
        "UNIV. SOC & ENV",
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
        ["Titulaire", "", "Directeur"],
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


