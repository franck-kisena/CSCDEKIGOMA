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
from classe_4eme_commerciale.decorators import check_access
from base.models import Periode,Ajouter_les_notes,Classe,Tous_les_eleves,Ajouter_les_notes_pour_examens,Semestre
from .forms import (Ajouter_notes_religion_4eme_cg_Form,Ajouter_notes_e_v_4eme_cg_Form,Ajouter_notes_e_v_4eme_cg_Form_pour_examens,Ajouter_notes_activites_complementaires_4eme_cg_Form,Ajouter_notes_activites_complementaires_4eme_cg_Form_pour_examens,modifie_notes_d_un_eleve_4eme_cg_Form,Ajouter_notes_e_c_m_4eme_cg_Form,Ajouter_notes_e_c_m_4eme_cg_Form_pour_examens,Ajouter_notes_anglais_4eme_cg_Form,Ajouter_notes_anglais_4eme_cg_Form_pour_examens,Ajouter_notes_francais_4eme_cg_Form,Ajouter_notes_francais_4eme_cg_Form_pour_examens,Ajouter_notes_religion_4eme_cg_Form_pour_examens,Ajouter_notes_fiscalite_4eme_cg_Form,
                    Ajouter_notes_fiscalite_4eme_cg_Form_pour_examens,Ajouter_notes_droit_4eme_cg_Form,Ajouter_notes_droit_4eme_cg_Form_pour_examens,Ajouter_notes_comptabilite_generale_4eme_cg_Form_pour_examens,Ajouter_notes_informatique_4eme_cg_Form,Ajouter_notes_informatique_4eme_cg_Form_pour_examens,Ajouter_notes_math_generale_4eme_cg_Form,Ajouter_notes_math_generale_4eme_cg_Form_pour_examens,Ajouter_notes_comptabilite_analytique_4eme_cg_Form,Ajouter_notes_comptabilite_analytique_4eme_cg_Form_pour_examens,
                    Ajouter_notes_education_physique_4eme_cg_Form,Ajouter_notes_education_physique_4eme_cg_Form_pour_examens,Ajouter_notes_comptabilite_generale_4eme_cg_Form,Ajouter_notes_deontologie_professionnelle_4eme_cg_Form,Ajouter_notes_deontologie_professionnelle_4eme_cg_Form_pour_examens,Ajouter_notes_economic_de_developpement_4eme_cg_Form,Ajouter_notes_economic_de_developpement_4eme_cg_Form_pour_examens,Ajouter_notes_finances_publique_4eme_cg_Form,Ajouter_notes_finances_publique_4eme_cg_Form_pour_examens,Ajouter_notes_pratique_professionnelle_4eme_cg_Form,
                    Ajouter_notes_organisation_des_entreprises_4eme_cg_Form,Ajouter_notes_organisation_des_entreprises_4eme_cg_Form_pour_examens,Ajouter_notes_correspondance_com_anglais_4eme_cg_Form,Ajouter_notes_correspondance_com_anglais_4eme_cg_Form_pour_examens,Ajouter_notes_correspondance_com_francais_4eme_cg_Form_pour_examens,Ajouter_notes_correspondance_com_francais_4eme_cg_Form,modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens,Ajouter_notes_pratique_professionnelle_4eme_cg_Form_pour_examens)


# Create your views here.
###          <----------------------------------------------------------------------------------->
###                <------------    VUE POUR   AFFICHER LES NOTES DES PERIODES   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("religion")
@login_required
def religion_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="religion",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/religion.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("correspondance com.Anglais")
@login_required    
def correspondance_com_anglais_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="correspondance com.Anglais",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/c_c_a.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("correspondance com.Français")
@login_required      
def correspondance_com_francais_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="correspondance com.Français",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/c_c_f.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')    

@check_access("deontologie professionnelle")
@login_required 
def deontologie_professionnelle_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="deontologie professionnelle",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/deontologie_professionnelle.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education à la vie")
@login_required 
def e_v_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education à la vie",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/e_v.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')    

@check_access("education civique et morale")
@login_required 
def e_c_m_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education civique et morale",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/e_c_m.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("education physique")
@login_required     
def education_physique_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education physique",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/education_physique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("finances publique")
@login_required    
def finances_publique_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="finances publique",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/finances_publique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("fiscalite")
@login_required
def fiscalite_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="fiscalite",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/fiscalite.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')    

@check_access("activites complementaires")
@login_required    
def activites_complementaires_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="activites complementaires",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/activites_complementaires.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("droit")
@login_required   
def droit_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="droit",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/droit.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("economic de developpement")
@login_required     
def economic_de_developpement_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="economic de developpement",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/economic_de_developpement.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("math generale")
@login_required     
def math_generale_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="math generale",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/math_generale.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("organisation des entreprises")
@login_required
def organisation_des_entreprises_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="organisation des entreprises",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/organisation_des_entreprises.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("anglais")
@login_required 
def anglais_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="anglais",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/anglais.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("comptabilite analytique")
@login_required 
def comptabilite_analytique_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="comptabilite analytique",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/comptabilite_analytique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("français")
@login_required     
def francais_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="français",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/francais.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("informatique")
@login_required      
def informatique_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="informatique",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/informatique.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("comptabilite generale")
@login_required
def comptabilite_generale_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="comptabilite generale",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/comptabilite_generale.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')

@check_access("pratique professionnelle")
@login_required    
def pratique_professionnelle_4eme_cg_notes_periodes(request):
    try:
        periode = Periode.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="pratique professionnelle",periode__active=True)
        return render(request,'notes/4eme_commerciale/notes_periodes/pratique_professionnelle.html',context={'notes':notes,'periode':periode})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Periode.DoesNotExist:
        return render(request,'base/erros/error_404_for_periodes.html')


###          <----------------------------------------------------------------------------------->
###                  <------------    VUE POUR AFFICHER LES NOTES DES EXAMENS   ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("religion")
@login_required   
def religion_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="religion",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/religion.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("correspondance com.Français")
@login_required     
def correspondance_com_francais_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="correspondance com.Français",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/c_c_f.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("correspondance com.Anglais")
@login_required   
def correspondance_com_anglais_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="correspondance com.Anglais",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/c_c_a.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("deontologie professionnelle")
@login_required
def deontologie_professionnelle_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="deontologie professionnelle",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/deontologie_professionnelle.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education à la vie")
@login_required
def e_v_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education à la vie",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/e_v.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education civique et morale")
@login_required
def e_c_m_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education civique et morale",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/e_c_m.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("education physique")
@login_required    
def education_physique_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="education physique",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/education_physique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("finances publique")
@login_required    
def finances_publique_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="finances publique",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/finances_publique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("fiscalite")
@login_required 
def fiscalite_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="fiscalite",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/fiscalite.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("activites complementaires")
@login_required     
def activites_complementaires_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="activites complementaires",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/activites_complementaires.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("droit")
@login_required 
def droit_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="droit",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/droit.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("economic de developpement")
@login_required     
def economic_de_developpement_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="economic de developpement",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/economic_de_developpement.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("math generale")
@login_required    
def math_generale_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="math generale",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/math_generale.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("organisation des entreprises")
@login_required 
def organisation_des_entreprises_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="organisation des entreprises",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/organisation_des_entreprises.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("anglais")
@login_required     
def anglais_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="anglais",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/anglais.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("comptabilite analytique")
@login_required     
def comptabilite_analytique_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="comptabilite analytique",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/comptabilite_analytique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("français")
@login_required   
def francais_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="français",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/francais.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("informatique")
@login_required     
def informatique_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="informatique",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/informatique.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("comptabilite generale")
@login_required     
def comptabilite_generale_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="comptabilite generale",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/comptabilite_generale.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')

@check_access("pratique professionnelle")
@login_required    
def pratique_professionnelle_4eme_cg_notes_examens(request):
    try:
        semestre = Semestre.objects.get(active=True)
        classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
        notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=classe_4eme_cg,cours__nom="pratique professionnelle",semestre__active=True)
        return render(request,'notes/4eme_commerciale/notes_examens/pratique_professionnelle.html',context={'notes':notes,'semestre':semestre})
    except Classe.DoesNotExist:
        return render(request,'base/errors/error_404.html')
    except Semestre.DoesNotExist:
        return render(request, 'base/errors/error_404_semestre.html')






###          <----------------------------------------------------------------------------------->
###       <------------   VUE POUR LES FORMULAIRES D'AJOUTER ET MODIFIER NOTES DES PERIODES ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("religion")
@login_required 
def ajouter_notes_religion_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('religion_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_religion_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("religion")
@login_required 
def modifie_notes_de_eleve_religion_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="religion",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("correspondance com.Français")
@login_required 
def ajouter_notes_correspondance_com_francais_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_correspondance_com_francais_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('correspondance_com_francais_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('correspondance_com_francais_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_correspondance_com_francais_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("correspondance com.Français")
@login_required 
def modifie_notes_de_eleve_correspondance_com_francais_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="correspondance com.Français",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('correspondance_com_francais_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("correspondance com.Anglais")
@login_required 
def ajouter_notes_correspondance_com_anglais_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_correspondance_com_anglais_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('correspondance_com_anglais_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('correspondance_com_anglais_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_correspondance_com_anglais_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("correspondance com.Anglais")
@login_required 
def modifie_notes_de_eleve_correspondance_com_anglais_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="correspondance com.Anglais",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('correspondance_com_anglais_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("deontologie professionnelle")
@login_required 
def ajouter_notes_deontologie_professionnelle_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_deontologie_professionnelle_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('deontologie_professionnelle_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('deontologie_professionnelle_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_deontologie_professionnelle_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("deontologie professionnelle")
@login_required 
def modifie_notes_de_eleve_deontologie_professionnelle_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="deontologie professionnelle",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('deontologie_professionnelle_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education à la vie")
@login_required 
def ajouter_notes_e_v_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_e_v_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education à la vie")
@login_required 
def modifie_notes_de_eleve_e_v_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education à la vie",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education civique et morale")
@login_required 
def ajouter_notes_e_c_m_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_e_c_m_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education civique et morale")
@login_required 
def modifie_notes_de_eleve_e_c_m_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education civique et morale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("education physique")
@login_required 
def ajouter_notes_education_physique_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_education_physique_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education physique")
@login_required 
def modifie_notes_de_eleve_education_physique_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="education physique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("finances publique")
@login_required 
def ajouter_notes_finances_publique_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_finances_publique_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('finances_publique_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('finances_publique_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_finances_publique_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("finances publique")
@login_required  
def modifie_notes_de_eleve_finances_publique_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="finances publique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('finances_publique_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("fiscalite")
@login_required 
def ajouter_notes_fiscalite_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_fiscalite_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('fiscalite_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('fiscalite_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_fiscalite_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("fiscalite")
@login_required 
def modifie_notes_de_eleve_fiscalite_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="fiscalite",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('fiscalite_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("activites complementaires")
@login_required 
def ajouter_notes_activites_complementaires_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_activites_complementaires_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('activites_complementaires_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('activites_complementaires_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_activites_complementaires_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("activites complementaires")
@login_required 
def modifie_notes_de_eleve_activites_complementaires_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="activites complementaires",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('activites_complementaires_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("droit")
@login_required 
def ajouter_notes_droit_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_droit_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('droit_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('droit_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_droit_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("droit")
@login_required 
def modifie_notes_de_eleve_droit_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="droit",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('droit_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("economic de developpement")
@login_required 
def ajouter_notes_economic_de_developpement_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_economic_de_developpement_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('economic_de_developpement_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('economic_de_developpement_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_economic_de_developpement_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("economic de developpement")
@login_required 
def modifie_notes_de_eleve_economic_de_developpement_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="economic de developpement",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('economic_de_developpement_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("math generale")
@login_required 
def ajouter_notes_math_generale_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_math_generale_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('math_generale_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('math_generale_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_math_generale_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("math generale")
@login_required 
def modifie_notes_de_eleve_math_generale_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="math generale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('math_generale_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("organisation des entreprises")
@login_required 
def ajouter_notes_organisation_des_entreprises_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_organisation_des_entreprises_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('organisation_des_entreprises_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('organisation_des_entreprises_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_organisation_des_entreprises_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("organisation des entreprises")
@login_required 
def modifie_notes_de_eleve_organisation_des_entreprises_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="organisation des entreprises",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('organisation_des_entreprises_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("anglais")
@login_required 
def ajouter_notes_anglais_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_anglais_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("anglais")
@login_required 
def modifie_notes_de_eleve_anglais_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="anglais",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("comptabilite analytique")
@login_required 
def ajouter_notes_comptabilite_analytique_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_comptabilite_analytique_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('comptabilite_analytique_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('comptabilite_analytique_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_comptabilite_analytique_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("comptabilite analytique")
@login_required 
def modifie_notes_de_eleve_comptabilite_analytique_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="comptabilite analytique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('comptabilite_analytique_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("français")
@login_required 
def ajouter_notes_francais_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_francais_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("français")
@login_required 
def modifie_notes_de_eleve_francais_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="français",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("informatique")
@login_required 
def ajouter_notes_informatique_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_informatique_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("informatique")
@login_required 
def modifie_notes_de_eleve_informatique_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="informatique",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("comptabilite generale")
@login_required 
def ajouter_notes_comptabilite_generale_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_comptabilite_generale_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('comptabilite_generale_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('comptabilite_generale_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_comptabilite_generale_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("comptabilite generale")
@login_required 
def modifie_notes_de_eleve_comptabilite_generale_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="comptabilite generale",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('comptabilite_generale_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})

@check_access("pratique professionnelle")
@login_required 
def ajouter_notes_pratique_professionnelle_4eme_cg_pour_periodes(request):
    if request.method == 'POST':
        form = Ajouter_notes_pratique_professionnelle_4eme_cg_Form(request.POST)
        if form.is_valid():
            if Ajouter_les_notes.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],periode=form.cleaned_data['periode']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('pratique_professionnelle_4eme_cg_notes_periodes')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('pratique_professionnelle_4eme_cg_notes_periodes')
    else :
        form = Ajouter_notes_pratique_professionnelle_4eme_cg_Form()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("pratique professionnelle")
@login_required 
def modifie_notes_de_eleve_pratique_professionnelle_4eme_cg_pour_periodes(request, eleve_id):
    notes = Ajouter_les_notes.objects.get(eleve_id=eleve_id,cours__nom="pratique professionnelle",periode__active=True)
    if request.method == 'POST':
        form = modifie_notes_d_un_eleve_4eme_cg_Form(request.POST, instance=notes)
        if form.is_valid():
            form.save()
            eleve=form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('pratique_professionnelle_4eme_cg_notes_periodes')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form(instance=notes)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html', context={'form':form})



###          <----------------------------------------------------------------------------------->
###       <------------    VUE POUR LES FORMULAIRES D'AJOUTER ET MODIFIER NOTES LES EXAMENS ---------->        
###          <------------------------------------------------------------------------------------>

@check_access("religion")
@login_required 
def ajouter_notes_religion_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_religion_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('religion_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('religion_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_religion_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("religion")
@login_required 
def modifie_notes_de_eleve_religion_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="religion",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('religion_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("correspondance com.Français")
@login_required 
def ajouter_notes_correspondance_com_francais_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_correspondance_com_francais_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('correspondance_com_francais_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('correspondance_com_francais_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_correspondance_com_francais_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("correspondance com.Français")
@login_required 
def modifie_notes_de_eleve_correspondance_com_francais_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="correspondance com.Français",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('correspondance_com_francais_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("correspondance com.Anglais")
@login_required 
def ajouter_notes_correspondance_com_anglais_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_correspondance_com_anglais_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('correspondance_com_anglais_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('correspondance_com_anglais_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_correspondance_com_anglais_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("correspondance com.Anglais")
@login_required 
def modifie_notes_de_eleve_correspondance_com_anglais_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="correspondance com.Anglais",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('correspondance_com_anglais_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("deontologie professionnelle")
@login_required 
def ajouter_notes_deontologie_professionnelle_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_deontologie_professionnelle_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('deontologie_professionnelle_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('deontologie_professionnelle_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_deontologie_professionnelle_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("deontologie professionnelle")
@login_required 
def modifie_notes_de_eleve_deontologie_professionnelle_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="deontologie professionnelle",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('deontologie_professionnelle_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education à la vie")
@login_required 
def ajouter_notes_e_v_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_v_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_v_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_v_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_e_v_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education à la vie")
@login_required 
def modifie_notes_de_eleve_e_v_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education à la vie",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_v_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education civique et morale")
@login_required 
def ajouter_notes_e_c_m_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_e_c_m_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('e_c_m_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('e_c_m_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_e_c_m_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education civique et morale")
@login_required 
def modifie_notes_de_eleve_e_c_m_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education civique et morale",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('e_c_m_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("education physique")
@login_required 
def ajouter_notes_education_physique_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_education_physique_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('education_physique_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('education_physique_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_education_physique_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("education physique")
@login_required 
def modifie_notes_de_eleve_education_physique_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="education physique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('education_physique_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("finances publique")
@login_required 
def ajouter_notes_finances_publique_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_finances_publique_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('finances_publique_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('finances_publique_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_finances_publique_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("finances publique")
@login_required 
def modifie_notes_de_eleve_finances_publique_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="finances publique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('finances_publique_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("fiscalite")
@login_required 
def ajouter_notes_fiscalite_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_fiscalite_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('fiscalite_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('fiscalite_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_fiscalite_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("fiscalite")
@login_required 
def modifie_notes_de_eleve_fiscalite_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="fiscalite",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('fiscalite_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("activites complementaires")
@login_required 
def ajouter_notes_activites_complementaires_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_activites_complementaires_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('activites_complementaires_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('activites_complementaires_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_activites_complementaires_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("activites complementaires")
@login_required 
def modifie_notes_de_eleve_activites_complementaires_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="activites complementaires",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('activites_complementaires_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("droit")
@login_required 
def ajouter_notes_droit_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_droit_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('droit_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('droit_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_droit_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("droit")
@login_required 
def modifie_notes_de_eleve_droit_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="droit",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('droit_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("economic de developpement")
@login_required 
def ajouter_notes_economic_de_developpement_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_economic_de_developpement_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('economic_de_developpement_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('economic_de_developpement_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_economic_de_developpement_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("economic de developpement")
@login_required 
def modifie_notes_de_eleve_economic_de_developpement_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="economic de developpement",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('economic_de_developpement_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("math generale")
@login_required
def ajouter_notes_math_generale_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_math_generale_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('math_generale_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('math_generale_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_math_generale_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("math generale")
@login_required
def modifie_notes_de_eleve_math_generale_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="math generale",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('math_generale_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("organisation des entreprises")
@login_required
def ajouter_notes_organisation_des_entreprises_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_organisation_des_entreprises_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('organisation_des_entreprises_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('organisation_des_entreprises_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_organisation_des_entreprises_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("organisation des entreprises")
@login_required
def modifie_notes_de_eleve_organisation_des_entreprises_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="organisation des entreprises",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('organisation_des_entreprises_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("anglais")
@login_required
def ajouter_notes_anglais_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_anglais_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('anglais_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('anglais_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_anglais_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("anglais")
@login_required
def modifie_notes_de_eleve_anglais_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="anglais",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('anglais_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("comptabilite analytique")
@login_required
def ajouter_notes_comptabilite_analytique_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_comptabilite_analytique_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('comptabilite_analytique_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('comptabilite_analytique_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_comptabilite_analytique_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("comptabilite analytique")
@login_required
def modifie_notes_de_eleve_comptabilite_analytique_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="comptabilite analytique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('comptabilite_analytique_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("français")
@login_required
def ajouter_notes_francais_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_francais_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('francais_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('francais_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_francais_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("français")
@login_required
def modifie_notes_de_eleve_francais_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="français",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('francais_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("informatique")
@login_required
def ajouter_notes_informatique_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_informatique_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('informatique_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('informatique_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_informatique_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("informatique")
@login_required
def modifie_notes_de_eleve_informatique_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="informatique",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('informatique_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("comptabilite generale")
@login_required
def ajouter_notes_comptabilite_generale_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_comptabilite_generale_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('comptabilite_generale_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('comptabilite_generale_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_comptabilite_generale_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("comptabilite generale")
@login_required
def modifie_notes_de_eleve_comptabilite_generale_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="comptabilite generale",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('comptabilite_generale_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})

@check_access("pratique professionnelle")
@login_required
def ajouter_notes_pratique_professionnelle_4eme_cg_pour_examens(request):
    if request.method == 'POST':
        form = Ajouter_notes_pratique_professionnelle_4eme_cg_Form_pour_examens(request.POST)
        if form.is_valid():
            if Ajouter_les_notes_pour_examens.objects.filter(eleve=form.cleaned_data['eleve'],cours=form.cleaned_data['cours'],semestre=form.cleaned_data['semestre']).exists():
                messages.error(request, "Cet élève a déjà des notes !.")
                return redirect('pratique_professionnelle_4eme_cg_notes_examens')
            else :   
                form.save()
                eleve = form.cleaned_data['eleve']
                messages.success(request, f"les notes de {eleve} ont été ajouté avec succées !.")
                return redirect('pratique_professionnelle_4eme_cg_notes_examens')
    else :
        form = Ajouter_notes_pratique_professionnelle_4eme_cg_Form_pour_examens()
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/ajouter_note.html', context={'form':form})

@check_access("pratique professionnelle")
@login_required
def modifie_notes_de_eleve_pratique_professionnelle_4eme_cg_pour_examens(request, eleve_id):
    note = Ajouter_les_notes_pour_examens.objects.get(eleve=eleve_id,cours__nom="pratique professionnelle",semestre__active=True)
    if request.method == "POST":
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(request.POST, instance=note)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"les notes de {eleve} ont été modifié avec succées !.")
            return redirect('pratique_professionnelle_4eme_cg_notes_examens')
    else:
        form = modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(instance=note)
    return render(request, 'notes/4eme_commerciale/formulaires_4eme_cg/modifie_notes_de_eleve.html',context={'form':form})





@seul_le_titulaire_de("4eme annee CG")
@login_required
def calcule_des_notes_des_periodes_4eme_cg(request):
    try :
        periode = Periode.objects.get(active=True)
        classe_4eme_annee_cg = Tous_les_eleves.objects.filter(classe__nom='4eme annee CG',annee_scolaire__active=True)
        cours_de_sur_10point = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                                'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires']
        cours_de_sur_20point = ['math generale','droit','economic de developpement','organisation des entreprises']
        cours_de_sur_30point = ['anglais']
        cours_de_sur_40point = ['français','informatique','comptabilite analytique']
        cours_de_sur_50point = ['comptabilite generale']
        cours_de_sur_100point = ['pratique professionnelle']
        cours_cibler = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                        'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires',
                        'math generale','droit','economic de developpement','organisation des entreprises','anglais','français','informatique','comptabilite analytique',
                        'comptabilite generale','pratique professionnelle']
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules

        #ON CALCULES LES NOTES .
        for eleve in classe_4eme_annee_cg : #on utiliser la boucle for eleve in classe 4eme annee cg pour faire le calcul de notes eleve par eleve

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_10point,periode__active=True)#ici on recupere les notes des eleves des 7eme annee dans le cours cibler pour la periode qui est active
            total_notes_de_cours_de_sur_10point = sum([n.total() for n in notes]) #on calcul la totaliter des tous les notes

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_20point,periode__active=True)
            total_notes_de_cours_de_sur_20point = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_30point,periode__active=True)
            total_notes_de_cours_de_sur_30point = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_40point,periode__active=True)
            total_notes_de_cours_de_sur_40point = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_50point,periode__active=True)
            total_notes_de_cours_de_sur_50point = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_100point,periode__active=True)
            total_notes_de_cours_de_sur_100point = sum([n.total() for n in notes])

            ##CALCUL DES NOTES POUR TOUTES LES COURS .
            notes = Ajouter_les_notes.objects.filter(eleve=eleve,cours__nom__in=cours_cibler,periode__active=True)
            total_notes = sum([n.total() for n in notes])

            ##CALCULE DES POURCENTAGES POUR TOUTES LES COURS .
            maxima_general = 400
            pourcentage = round((total_notes / maxima_general) * 100, 2) #deux chiffre après la virgule 
            print(f"{pourcentage} %")

            totaliter_des_notes.append({'eleve':eleve,'total_notes_de_cours_de_sur_10point':total_notes_de_cours_de_sur_10point,'pourcentage':pourcentage,'total_notes_de_cours_de_sur_20point':total_notes_de_cours_de_sur_20point,'total_notes_de_cours_de_sur_30point':total_notes_de_cours_de_sur_30point,
                               'total_notes_de_cours_de_sur_40point':total_notes_de_cours_de_sur_40point,'total_notes':total_notes,'total_notes_de_cours_de_sur_50point':total_notes_de_cours_de_sur_50point,'total_notes_de_cours_de_sur_100point':total_notes_de_cours_de_sur_100point}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/4eme_annee_cg/totaliter_des_notes_des_periodes.html', context={'totaliter_des_notes':totaliter_des_notes,'periode':periode})
    except Periode.DoesNotExist:
        return render(request,'base/errors/error_404_for_periodes.html')

@seul_le_titulaire_de("4eme annee CG")
@login_required
def calcule_des_notes_des_examens_4eme_cg(request):
    try :
        semestre = Semestre.objects.get(active=True)
        classe_4eme_annee_cg = Tous_les_eleves.objects.filter(classe__nom='4eme annee CG',annee_scolaire__active=True)
        cours_de_sur_20point = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                                'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires']
        cours_de_sur_40point = ['math generale','droit','economic de developpement','organisation des entreprises']
        cours_de_sur_60point = ['anglais']
        cours_de_sur_80point = ['français','informatique','comptabilite analytique']
        cours_de_sur_100point = ['comptabilite generale']
        cours_cibler = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                        'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires',
                        'math generale','droit','economic de developpement','organisation des entreprises','anglais','français','informatique','comptabilite analytique',
                        'comptabilite generale',]
        totaliter_des_notes = [] #cette liste va recupere les resultats des calcules

        #ON CALCULES LES NOTES .
        for eleve in classe_4eme_annee_cg : #on utiliser la boucle for eleve in classe 4eme annee cg pour faire le calcul de notes eleve par eleve

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_20point,semestre__active=True)#ici on recupere les notes des eleves des 7eme annee dans le cours cibler pour la periode qui est active
            total_notes_de_cours_de_sur_20point = sum([n.note_de_eleve for n in notes]) #on calcul la totaliter des tous les notes

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_40point,semestre__active=True)
            total_notes_de_cours_de_sur_40point = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_60point,semestre__active=True)
            total_notes_de_cours_de_sur_60point = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_80point,semestre__active=True)
            total_notes_de_cours_de_sur_80point = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR SOUS TOTAL 
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_de_sur_100point,semestre__active=True)
            total_notes_de_cours_de_sur_100point = sum([n.note_de_eleve for n in notes])

            ##CALCUL DES NOTES POUR TOUTES LES COURS .
            notes = Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve,cours__nom__in=cours_cibler,semestre__active=True)
            total_notes = sum([n.note_de_eleve for n in notes])

            ##CALCULE DES POURCENTAGES POUR TOUTES LES COURS .
            maxima_general = 800
            pourcentage = round((total_notes / maxima_general) * 100, 2) #deux chiffre après la virgule 
            print(f"{pourcentage} %")

            totaliter_des_notes.append({'eleve':eleve,'total_notes_de_cours_de_sur_20point':total_notes_de_cours_de_sur_20point,'pourcentage':pourcentage,'total_notes_de_cours_de_sur_40point':total_notes_de_cours_de_sur_40point,'total_notes_de_cours_de_sur_60point':total_notes_de_cours_de_sur_60point,
                               'total_notes_de_cours_de_sur_80point':total_notes_de_cours_de_sur_80point,'total_notes':total_notes,'total_notes_de_cours_de_sur_100point':total_notes_de_cours_de_sur_100point}) #on ajouter les resultats dans la liste resultats qui va nous permetre de voir le resultats
            print(totaliter_des_notes) #ici on verifie ci vrement la variable resultats à des valeur .
        return render(request,'totaliter_des_notes/4eme_annee_cg/totaliter_des_notes_des_examens.html', context={'totaliter_des_notes':totaliter_des_notes,'semestre':semestre})
    except Semestre.DoesNotExist:
        return render(request,'base/errors/error_404_semestre.html')
    


###          <===================================================================================>
###                <=========    VUE POUR GENERER LES PDF POUR LES PERIODES    ==========>        
###          <===================================================================================>

def anglais_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="anglais",periode__active=True)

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

def activites_complementaires_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="activites complementaires 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Activites complementaires &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="activites complementaires",periode__active=True)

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

def correspondance_com_anglais_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="correspondance com anglais 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> C.C.A &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="correspondance com.Anglais",periode__active=True)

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

def correspondance_com_francais_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="correspondance com.Français 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> C.C.F &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="correspondance com.Français",periode__active=True)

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

def comptabilite_analytique_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="comptabilite analytique 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Comptabilité analytique &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="comptabilite analytique",periode__active=True)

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

def comptabilite_generale_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="comptabilite generale 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Comptabilité generale &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="comptabilite generale",periode__active=True)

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

def deontologie_professionnelle_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="deontologie professionnelle 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Déontologie professionnelle &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="deontologie professionnelle",periode__active=True)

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

def droit_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="droit 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Droit &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="droit",periode__active=True)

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

def e_c_m_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education civique et morale",periode__active=True)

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

def e_v_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education à la vie",periode__active=True)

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

def economic_de_developpement_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="economic de developpement 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Economic de developpement &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="economic de developpement",periode__active=True)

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

def education_physique_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education physique",periode__active=True)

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

def finances_publique_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="finances publique 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Finances publique &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="finances publique",periode__active=True)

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

def fiscalite_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="fiscalite 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Fiscalité &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="fiscalite",periode__active=True)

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

def francais_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="français 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="français",periode__active=True)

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

def informatique_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="informatique",periode__active=True)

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

def math_generale_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="math generale 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Math generale &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="math generale",periode__active=True)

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

def organisation_des_entreprises_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="organisation des entreprises 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Organisation des entreprises &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="organisation des entreprises",periode__active=True)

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

def pratique_professionnelle_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="pratique professionnelle 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Pratique professionnelle &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="pratique professionnelle",periode__active=True)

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

def religion_4eme_cg_pdf_pour_periode(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 4eme cg notes pour periode.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Religion &nbsp;&nbsp;&nbsp; "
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

    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="religion",periode__active=True)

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


def anglais_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anglais 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="anglais",semestre__active=True)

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

def activites_complementaires_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="activites complementaires 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Activites complementaires &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="activites complementaires",semestre__active=True)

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

def correspondance_com_anglais_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="correspondance com anglais 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> C.C.A &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="correspondance com.Anglais",semestre__active=True)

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

def correspondance_com_francais_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="correspondance com français 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> C.C.F &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="correspondance com.Français",semestre__active=True)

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

def comptabilite_analytique_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="comptabilite analytique 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Comptabilite analytique &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="comptabilite analytique",semestre__active=True)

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

def comptabilite_generale_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="comptabilite generale 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Comptabilite generale &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="comptabilite generale",semestre__active=True)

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

def deontologie_professionnelle_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="deontologie professionnelle 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Deontologie professionnelle &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="deontologie professionnelle",semestre__active=True)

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

def droit_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="droit 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Droit &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="droit",semestre__active=True)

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

def e_c_m_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_c_m 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education civique et morale",semestre__active=True)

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

def e_v_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="e_v 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education à la vie",semestre__active=True)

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

def economic_de_developpement_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="economic de developpement 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Economic de developpement &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="economic de developpement",semestre__active=True)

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

def education_physique_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="education physique 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="education physique",semestre__active=True)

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

def finances_publique_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="finances publique 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Finances publique &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="finances publique",semestre__active=True)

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

def fiscalite_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="fiscalite 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Fiscalité &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="fiscalite",semestre__active=True)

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

def francais_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="français 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="français",semestre__active=True)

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

def informatique_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="informatique 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="informatique",semestre__active=True)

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

def math_generale_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="math generale 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Math génerale &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="math generale",semestre__active=True)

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

def organisation_des_entreprises_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="organisation des entreprises 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Organisation des entreprises &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="organisation des entreprises",semestre__active=True)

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

def pratique_professionnelle_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="pratique professionnelle 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
        "<b>Cours :</b> Pratique professionnelle &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="pratique professionnelle",semestre__active=True)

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

def religion_4eme_cg_pdf_pour_examens(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="religion 4eme annee CG notes pour examens.pdf"'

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
        "<b>Classe :</b> 4éme année CG &nbsp;&nbsp;&nbsp; "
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
    les_eleves_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    notes = Ajouter_les_notes_pour_examens.objects.filter(eleve__classe=les_eleves_4eme_cg,cours__nom="religion",semestre__active=True)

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






def totaliter_des_notes_4eme_annee_cg_pdf_periodes(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter des notes 4eme cg pour les periodes.pdf"'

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
        f"TOTALITÉ DES NOTES POUR LES PERIODES EN 4éme ANNÉE CG<br/>Période : {periode.nom} <br/> Géneréz :le {datetime.now().strftime('%d/%m/%Y')}",
        titre_style
    ))

    # ===================== DONNÉES =====================
    eleves = Tous_les_eleves.objects.filter(classe__nom='4eme annee CG',annee_scolaire__active=True)

    cours_10 = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                                'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires']
    cours_20 = ['math generale','droit','economic de developpement','organisation des entreprises']
    cours_30 = ['anglais']
    cours_40 = ['français','informatique','comptabilite analytique']
    cours_50 = ['comptabilite generale']
    cours_100 = ['pratique professionnelle']

    cours_tous = cours_10 + cours_20 + cours_30 + cours_40 + cours_50 + cours_100

    # ===================== TABLEAU =====================
    data = [[
        "N°",
        "Noms",
        "/10",
        "/20",
        "/30",
        "/40",
        "/50",
         "/100",
        "TOTAL /400",
        "%"
    ]]

    i = 1
    for eleve in eleves:

        total_10 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_10, periode__active=True))

        total_20 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_20, periode__active=True))

        total_30 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_30, periode__active=True))

        total_40 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_40, periode__active=True))

        total_50 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_50, periode__active=True))

        total_100 = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_100, periode__active=True))

        total_general = sum(n.total() for n in Ajouter_les_notes.objects.filter(eleve=eleve, cours__nom__in=cours_tous, periode__active=True))

        pourcentage = round((total_general / 400) * 100, 2)

        eleve_nom = Paragraph(
            f"{eleve.nom} {eleve.postnom} {eleve.prenom}",
            styles["Normal"]
        )

        data.append([
            i,
            eleve_nom,
            total_10,
            total_20,
            total_30,
            total_40,
            total_50,
            total_100,
            total_general,
            f"{pourcentage} %"
        ])
        i += 1

    table = Table(
        data,
        repeatRows=1,
        colWidths=[40, 260, 55, 55, 55, 55, 65, 80, 50]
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

def totaliter_des_notes_4eme_annee_cg_pdf_examens(request):
    buffer = BytesIO()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="totaliter notes 4eme cg pour les examens.pdf"'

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
    semestre_active = Semestre.objects.get(active=True)
    elements.append(Paragraph(
        f"TOTALITÉ DES NOTES POUR LES EXAMENS EN 4eme ANNÉE CG<br/>Semestre : {semestre_active} <br/> Générer :le {datetime.now().strftime('%d/%m/%Y')}",
        titre_style
    ))

    # ===================== DONNÉES =====================
    semestre = Semestre.objects.get(active=True)

    eleves = Tous_les_eleves.objects.filter(classe__nom='4eme annee CG',annee_scolaire__active=True)

    cours_20 = ['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                                'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires']
    cours_40 = ['math generale','droit','economic de developpement','organisation des entreprises']
    cours_60 = ['anglais']
    cours_80 = ['français','informatique','comptabilite analytique']
    cours_100 = ['comptabilite generale']

    cours_tous = cours_20 + cours_40 + cours_60 + cours_80 + cours_100

    # ===================== TABLEAU =====================
    data = [[
        "N°",
        "Noms",
        " /20",
        " /40",
        " /60",
        " /80",
        " /100",
        "TOTAL /800",
        "%"
    ]]

    i = 1
    for eleve in eleves:
        total_20 = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_20, semestre__active=True))

        total_40 = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_40, semestre__active=True))

        total_60 = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_60, semestre__active=True))

        total_80 = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_80, semestre__active=True))

        total_100 = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_100, semestre__active=True))

        total_general = sum(n.note_de_eleve for n in Ajouter_les_notes_pour_examens.objects.filter(eleve=eleve, cours__nom__in=cours_tous, semestre__active=True))

        pourcentage = round((total_general / 800) * 100, 2)

        eleve_nom = Paragraph(
            f"{eleve.nom} {eleve.postnom} {eleve.prenom}",
            styles["Normal"]
        )

        data.append([
            i,
            eleve_nom,
            total_20,
            total_40,
            total_60,
            total_80,
            total_100,
            total_general,
            f"{pourcentage} %"
        ])
        i += 1

    table = Table(
        data,
        repeatRows=1,
        colWidths=[40, 260, 60, 60, 60, 60, 70, 80, 50]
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




