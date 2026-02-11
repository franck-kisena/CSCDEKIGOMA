from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.conf import settings
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,Paragraph, Spacer, Image)
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from datetime import datetime
import os
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Sum
from django.db.models import Q
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import redirect,render,HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login as auth_login , logout
from .decorators import seul_comptable,seul_prefet
from .models import CustomUser,Tous_les_eleves,Periode,Semestre,Annee_scolaire,Frais_a_payer,Frais_scolaire,Cours,Ajouter_les_notes,Permitions,Classe,Detail_interros,Detail_examens
from .forms import (inscriptionForm,modifie_profileForm,Nouveau_mot_de_passe,Changer_le_mot_de_passeForm,Ajouter_un_eleve,ajouter_un_titulaireForm,modifie_un_eleve_form,modifie_une_periodeForm,frais_scolaire_7emeForm,Cree_une_periode,Cree_une_semestre,modifie_une_semestreForm,modifie_une_annee_scolaireForm,Cree_une_annee_scolaire,frais_scolaire_1ere_cgForm,frais_scolaire_1ere_scForm,frais_scolaire_2eme_cgForm,frais_scolaire_2eme_scForm,frais_scolaire_3eme_cgForm,frais_scolaire_3eme_scForm,frais_scolaire_4eme_cgForm,
                    modifie_frais_des_eleveForm,email_pour_changer_mot_de_passe,Ajouter_detail_examens,modifie_detail_examensForm,modifie_detail_interrosForm,Ajouter_detail_interros,frais_a_payerForm,modifie_frais_scolaire_a_payerForm,frais_scolaire_4eme_scForm,frais_scolaire_8emeForm,donner_des_permitions_7emeForm,comptable_permitionsForm,modifier_le_comptableForm,donner_des_permitions_1ere_cgForm,donner_des_permitions_1ere_scForm,donner_des_permitions_2eme_cgForm,donner_des_permitions_2eme_scForm,donner_des_permitions_3eme_cgForm,donner_des_permitions_3eme_scForm,donner_des_permitions_4eme_cgForm,donner_des_permitions_4eme_scForm,donner_des_permitions_8emeForm)


# Create your views here.
#===========================================================================================================
###                         <-------- """ SYSTEME D'AUTHENTIFICATION """ --------->                      ###
#===========================================================================================================
def connection(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password1')
        user = authenticate(request, username=email,password=password)
        if user is not None:
            auth_login(request,user)
            print("Bienvenue dans le site !.")
            return redirect('documentation')
        else:
            print("ERREUR TECHNIQUE !.")
            return render(request, 'base/connection.html', context={'error': "Votre email ou mot de passe est incorrecte."})
    return render(request, 'base/connection.html')

def inscription(request):
    if request.method == 'POST':
        form = inscriptionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            print("L'utilisateur est cree avec success !.")
            user = form.cleaned_data.get('username')
            messages.success(request, f"{user} Votre compte a étè crée avec success !. ")
            print(form)
            return redirect('page_de_connection')
        else:
            print(form.errors)
    else:
        form = inscriptionForm()
    return render(request,'base/inscription.html', context={'form':form})

@login_required
def quitter(request):
    logout(request)
    return redirect('page_de_connection')

@login_required
def modifie_profile(request,id):
    utilisateur = CustomUser.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_profileForm(request.POST, instance=utilisateur)
        if form.is_valid():
            form.save()
            messages.success(request, "Vous avais modifie votre profile !.")
            return redirect('profile')
    else :
        form = modifie_profileForm(instance=utilisateur)
    return render(request, 'base/modifie.html',context={'form':form})

#POUR LES UTILISATEURS CONNECTER .
@login_required
def changer_mot_de_passe_user_connecter(request):
    if request.method == 'POST':
        form = Changer_le_mot_de_passeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            print("VOUS AVAIS MODIFIE VOTRE MOT DE PASSE AVEC SUCCESS")
            #ICI ON GARDE L'UTILISATEUR CONNECTER.
            update_session_auth_hash(request, user)
            messages.success(request, "Votre mot de passe a étè modifié avec succès.")
            return redirect('profile')
    else :
        print("ERREUR VOS INFO EST INCORRECTE.")
        form = Changer_le_mot_de_passeForm(user=request.user)
    return render(request, 'base/changer_password.html', context={'form':form})

def changer_le_mot_de_passe_par_email(request):
    if request.method == "POST":
        form = email_pour_changer_mot_de_passe(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            users = CustomUser.objects.filter(email=email)

            if users.exists():
                for user in users:

                    protocol = 'https' if request.is_secure() else 'http'

                    subject = "Réinitialisation du mot de passe"
                    message = render_to_string(
                        'base/registration/message.html',
                        {
                            'user': user,
                            'domain': get_current_site(request).domain,
                            'protocol': protocol,
                            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                            'token': default_token_generator.make_token(user),
                        }
                    )

                    send_mail(
                        subject,
                        message,
                        settings.DEFAULT_FROM_EMAIL,
                        [user.email],
                        fail_silently=False,
                    )

            messages.success(request, "Un email vient de vous être envoyé. Vérifiez votre boîte de réception 📩 ")
    else:
        form = email_pour_changer_mot_de_passe()

    return render(request,'base/registration/password_reset_email.html', {'form': form})


#POUR LES UTILISATEURS QUI ONT OUBLIER LEUR MOT DE PASSE.
def nouveau_mot_de_passe(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = CustomUser.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if request.method == "POST":
            form = Nouveau_mot_de_passe(request.POST)
            if form.is_valid():
                user.set_password(form.cleaned_data['new_password1'])
                user.save()
                messages.success(request, "Mot de passe modifié avec succès.")
        else:
            form = Nouveau_mot_de_passe()
        return render(request,'base/registration/nouveau_mot_de_passe.html', context={'form': form})
    
    else:
        messages.error(request, "Lien invalide ou expiré.")
        return redirect('nouveau_mot_de_passe')
    
def nouveau_mot_de_passe_compler(request):
    return render(request, 'base/registration/nouveau_mot_de_passe.html')

@login_required
def documentation(request):
    return render(request, 'base/documentation.html')

@login_required
def erreur_access(request):
    return render(request, 'base/errors/error_access.html')

@login_required
def erreur_access_refuser(request):
    return render(request, 'base/errors/erreur_access_refuser.html')

@seul_prefet
@login_required
def tableau_de_bord(request):
    try:
        nombre_des_eleves = Tous_les_eleves.objects.filter(annee_scolaire__active=True).count()
        #ON RECUPERE LES ELEVES DU SEXE M ET DU SEXE F.
        nombre_des_eleves_sexe_M = Tous_les_eleves.objects.filter(annee_scolaire__active=True,sexe="masculin").count()
        nombre_des_eleves_sexe_F = Tous_les_eleves.objects.filter(annee_scolaire__active=True,sexe="femimin").count()
        #ON PREND LA TOTALITER DU MONTANT PAYER DE TOUTES LES ELEVES PAR SEMESTRE ACTIVE.
        total_payer = Frais_scolaire.objects.filter(semestre__active=True).aggregate(Sum('montant_payer'))['montant_payer__sum'] or 0
        #ON RECUPER LES PROFESSEUR DISPONIBLE SUR LE SYSTEME.
        nombre_de_professeur = CustomUser.objects.all().count()
        periode_active = Periode.objects.get(active=True)
        semestre_active = Semestre.objects.get(active=True)
        #ON RECUPERE 5 PREMIER ELEVE DISPONIBLE DANS LE SYSTEME.
        periode = Periode.objects.get(active=True)
        context = {'nombre_des_eleves':nombre_des_eleves,'nombre_des_eleves_sexe_M':nombre_des_eleves_sexe_M,'periode_active':periode_active,'semestre_active':semestre_active,
                'nombre_des_eleves_sexe_F':nombre_des_eleves_sexe_F,'nombre_de_professeur':nombre_de_professeur,'total_payer':total_payer,'periode':periode}
        return render(request, 'base/index.html', context)
    except Periode.DoesNotExist:
        return render(request,'base/errors/error_404_for_periodes.html')


@login_required
def liste_des_eleves(request):
    try:
        les_eleves = Tous_les_eleves.objects.filter(annee_scolaire__active=True).order_by('-classe')
        #PAGINATION
        paginator = Paginator(les_eleves, 30)
        numero_de_page = request.GET.get('page')
        post_in_page = paginator.get_page(numero_de_page)
        return render(request,'base/liste_des_eleves.html' , context={'les_eleves':les_eleves,'post_in_page':post_in_page})
    except Tous_les_eleves.DoesNotExist:
        return render(request, 'base/errors/error_liste_des_eleves.html')

@login_required
def bar_de_recherche(request):
    #VIEW POUR LA BAR DE RECHERCHE 
        query = request.GET.get('q')
        if query:
            les_eleves= Tous_les_eleves.objects.filter(Q(annee_scolaire__active=True,nom__icontains=query) | Q(annee_scolaire__active=True,prenom__icontains=query))
        return render(request, 'base/bar_de_recherche.html',context={'les_eleves':les_eleves,'query':query})

@login_required
def profile(request):
    detail_des_interros = Detail_interros.objects.filter(professeur=request.user,periode__active=True).order_by('-id')
    detail_des_examens = Detail_examens.objects.filter(professeur=request.user,semestre__active=True).order_by('-id')
    return render(request, 'base/profile.html', context={'detail_des_interros':detail_des_interros,'detail_des_examens':detail_des_examens})

@seul_prefet
@login_required
def utilisateurs(request):
    utilisateurs = CustomUser.objects.all()
    return render(request, 'base/utilisateurs.html',context={'utilisateurs':utilisateurs})

@seul_prefet
@login_required
def titulaire(request):
    titulaires = Permitions.objects.filter(titulaire=True)
    return render(request, 'base/titulaire.html', context={'titulaires':titulaires})

@seul_prefet
@login_required
def comptable(request):
    comptables = Permitions.objects.filter(comptable=True)
    return render(request, 'base/comptable.html', context={'comptables':comptables})

@seul_prefet
@login_required
def frais_a_payer(request):
    frais_a_payers = Frais_a_payer.objects.all()
    return render(request, 'base/frais_a_payer.html', context={'frais_a_payers':frais_a_payers})

@seul_prefet
@login_required
def annee_scolaire(request):
    annee_scolaires = Annee_scolaire.objects.all()
    return render(request, 'base/annee_scolaire.html',context={'annee_scolaires':annee_scolaires})

@seul_prefet
@login_required
def semestres(request):
    semestres = Semestre.objects.filter(annee_scolaire__active=True)
    return render(request, 'base/semestres.html',context={'semestres':semestres})

@seul_prefet
@login_required
def periodes(request):
    periodes = Periode.objects.filter(semestre__active=True)
    return render(request, 'base/periodes.html',context={'periodes':periodes})


###          <------------------------------------------------------------------------------------>
###          <------------    VUE POUR AFFICHER LES FRAIS SCOLAIRE DANS CHAQUE CLASSE  ----------->        
###          <------------------------------------------------------------------------------------>


@seul_comptable
@login_required
def frais_scolaires_7eme_annee(request):
    try:
        classe_7eme = Classe.objects.get(nom="7eme annee")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe_7eme,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_7eme.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_8eme_annee(request):
    try:
        classe = Classe.objects.get(nom="8eme annee")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_8eme.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_1ere_SC(request):
    try:
        classe = Classe.objects.get(nom="1ere annee SC")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_1ere_SC.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_1ere_CG(request):
    try:
        classe = Classe.objects.get(nom="1ere annee CG")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_1ere_CG.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_2eme_SC(request):
    try:
        classe = Classe.objects.get(nom="2eme annee SC")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_2eme_SC.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_2eme_CG(request):
    try:
        classe = Classe.objects.get(nom="2eme annee CG")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_2eme_CG.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_3eme_SC(request):
    try:
        classe = Classe.objects.get(nom="3eme annee SC")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_3eme_SC.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_3eme_CG(request):
    try:
        classe = Classe.objects.get(nom="3eme annee CG")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_3eme_CG.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_4eme_SC(request):
    try:
        classe = Classe.objects.get(nom="4eme annee SC")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_4eme_SC.html', context={'frais_scolaires':frais_scolaires})

@seul_comptable
@login_required
def frais_scolaires_4eme_CG(request):
    try:
        classe = Classe.objects.get(nom="4eme annee CG")
        frais_scolaires = Frais_scolaire.objects.filter(eleve__classe=classe,semestre__active=True)
    except Classe.DoesNotExist:
        raise render(request,'base/errors/error_404.html')
    return render(request,'frais_scolaires/classe_4eme_CG.html', context={'frais_scolaires':frais_scolaires})


###          <----------------------------------------------------------------------------------->
###    <------------    VUE POUR AFFICHER LES PERMITIONS DANS CHAQUE CLASSE  ---------->        
###          <------------------------------------------------------------------------------------>


@seul_prefet
@login_required
def permition_7eme(request):
    classe_7eme = Classe.objects.get(nom="7eme annee")
    permitions = Permitions.objects.filter(classe__nom=classe_7eme)
    return render(request, 'permitions/permition_7eme.html',context={'permitions':permitions})

@seul_prefet
@login_required
def permition_8eme(request):
    classe_8eme = Classe.objects.get(nom="8eme annee")
    permitions = Permitions.objects.filter(classe__nom=classe_8eme)
    return render(request, 'permitions/permition_8eme.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_1ere_sc(request):
    classe_1ere_sc = Classe.objects.get(nom="1ere annee SC")
    permitions = Permitions.objects.filter(classe__nom=classe_1ere_sc)
    return render(request, 'permitions/permition_1ere_sc.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_1ere_cg(request):
    classe_1ere_cg = Classe.objects.get(nom="1ere annee CG")
    permitions = Permitions.objects.filter(classe__nom=classe_1ere_cg)
    return render(request, 'permitions/permition_1ere_cg.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_2eme_sc(request):
    classe_2eme_cg = Classe.objects.get(nom="2eme annee SC")
    permitions = Permitions.objects.filter(classe__nom=classe_2eme_cg)
    return render(request, 'permitions/permition_2eme_sc.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_2eme_cg(request):
    classe_2eme_cg = Classe.objects.get(nom="2eme annee CG")
    permitions = Permitions.objects.filter(classe__nom=classe_2eme_cg)
    return render(request, 'permitions/permition_2eme_cg.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_3eme_sc(request):
    classe_3eme_sc = Classe.objects.get(nom="3eme annee SC")
    permitions = Permitions.objects.filter(classe__nom=classe_3eme_sc)
    return render(request, 'permitions/permition_3eme_sc.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_3eme_cg(request):
    classe_3eme_cg = Classe.objects.get(nom="3eme annee CG")
    permitions = Permitions.objects.filter(classe__nom=classe_3eme_cg)
    return render(request, 'permitions/permition_3eme_cg.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_4eme_sc(request):
    classe_4eme_sc = Classe.objects.get(nom="4eme annee SC")
    permitions = Permitions.objects.filter(classe__nom=classe_4eme_sc)
    return render(request, 'permitions/permition_4eme_sc.html', context={'permitions':permitions})

@seul_prefet
@login_required
def permition_4eme_cg(request):
    classe_4eme_cg = Classe.objects.get(nom="4eme annee CG")
    permitions = Permitions.objects.filter(classe__nom=classe_4eme_cg)
    return render(request, 'permitions/permition_4eme_cg.html', context={'permitions':permitions})



###          <----------------------------------------------------------------------------------->
###    <------------    VUE POUR LES FORMULAIRES D'AJOUER ET MODIFIER ANNEE SCOLAIRES,SEMESTRES,PERIODES  ---------->        
###          <------------------------------------------------------------------------------------>

@seul_prefet
@login_required
def cree_une_annee_scolaire(request):
    if request.method == 'POST':
        form = Cree_une_annee_scolaire(request.POST)
        if form.is_valid():
            form.save()
            nom = form.cleaned_data['nom']
            messages.success(request, f"L'année scolaire {nom} a été crée avec succées !.")
            return redirect('annee_scolaires')
    else:
        form = Cree_une_annee_scolaire()
    return render(request, 'base/cree_une_annee_scolaire.html', context={'form':form})

@seul_prefet
@login_required
def modifie_une_annee_scolaire(request,id):
    annee_scolaire=Annee_scolaire.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_une_annee_scolaireForm(request.POST, instance=annee_scolaire)
        if form.is_valid():
            form.save()
            nom=form.cleaned_data['nom']
            messages.success(request, f"L'année scolaire {nom} a été modifié avec succées !.")
            return redirect('annee_scolaires')
    else:
        form = Cree_une_annee_scolaire(instance=annee_scolaire)
    return render(request, 'base/modifie.html',context={'form':form})

@seul_prefet
@login_required
def cree_une_periode(request):
    if request.method == 'POST':
        form = Cree_une_periode(request.POST)
        if form.is_valid():
            form.save()
            nom = form.cleaned_data['nom']
            messages.success(request, f"La {nom} a été crée avec succées !.")
            return redirect('periodes')
    else:
        form = Cree_une_periode()
    return render(request, 'base/cree_une_periode.html', context={'form':form})

@seul_prefet
@login_required
def modifie_une_periode(request,id):
    periode=Periode.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_une_periodeForm(request.POST, instance=periode)
        if form.is_valid():
            form.save()
            nom=form.cleaned_data['nom']
            messages.success(request, f"La {nom} a été modifié avec succées !.")
            return redirect('periodes')
    else:
        form = Cree_une_periode(instance=periode)
    return render(request, 'base/modifie.html',context={'form':form})

@seul_prefet
@login_required
def cree_une_semestre(request):
    if request.method == 'POST':
        form = Cree_une_semestre(request.POST)
        if form.is_valid():
            form.save()
            nom=form.cleaned_data['nom']
            messages.success(request, f"La {nom} a été crée avec succées !.")
            return redirect('semestres')
    else:
        form = Cree_une_semestre()
    return render(request, 'base/cree_une_semestre.html', context={'form':form})

@seul_prefet
@login_required
def modifie_une_semestre(request,id):
    periode=Semestre.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_une_semestreForm(request.POST, instance=periode)
        if form.is_valid():
            form.save()
            nom=form.cleaned_data['nom']
            messages.success(request, f"La {nom} a été modifié avec succées !.")
            return redirect('semestres')
    else:
        form = Cree_une_semestre(instance=periode)
    return render(request, 'base/modifie.html',context={'form':form})

@seul_prefet
@login_required
def ajouter_un_eleve(request):
    if request.method == 'POST':
        form = Ajouter_un_eleve(request.POST)
        if form.is_valid():
            form.save()
            nom=form.cleaned_data['nom']
            postnom = form.cleaned_data['postnom']
            prenom = form.cleaned_data['prenom']
            messages.success(request, f"L'élève {nom} {postnom} {prenom} a été ajouté avec succées !.")
            return redirect('liste_des_eleves')
    else :
        form = Ajouter_un_eleve()
    return render(request, 'base/ajouter_un_eleve.html', context={'form':form})

@seul_prefet
@login_required
def modifie_un_eleve(request,id):
    eleve = Tous_les_eleves.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_un_eleve_form(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            nom = form.cleaned_data['nom']
            postnom = form.cleaned_data['postnom']
            prenom = form.cleaned_data['prenom']
            messages.success(request, f"L'élève {nom} {postnom} {prenom} a été modifié avec succées !.")
            return redirect('liste_des_eleves')
    else:
        form = modifie_un_eleve_form(instance=eleve)
    return render(request, 'base/modifie.html',context={'form':form})





@login_required
def ajouter_detail_interros(request):
    if request.method == 'POST':
        form = Ajouter_detail_interros(request.POST, user=request.user)
        if form.is_valid():
            if Detail_interros.objects.filter(classe=form.cleaned_data['classe'],cours=form.cleaned_data['cours'],numero_interro = form.cleaned_data['numero_interro'],periode=form.cleaned_data['periode']).exists():
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                numero_interro = form.cleaned_data['numero_interro']
                messages.error(request, f"Les details en {classe} cours {cours} pour {numero_interro} existe déjà.")
                return redirect('profile')
            else:
                interro = form.save(commit=False)
                interro.professeur = request.user #ON ASSIGNE LE PROF CONNECTER AU CHAMP PROFESSEUR.
                interro.save()
                classe=form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                messages.success(request, f"Les details de la {classe} {cours} ont été ajouté avec succées !.")
                return redirect('profile')
    else:
        form = Ajouter_detail_interros(user=request.user)
    return render(request, 'base/ajouter_un_eleve.html', context={'form':form})

@login_required
def modifie_detail_interros(request,id):
    details = Detail_interros.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_detail_interrosForm(request.POST, instance=details)
        if form.is_valid():
            if Detail_interros.objects.filter(classe=form.cleaned_data['classe'],cours=form.cleaned_data['cours'],numero_interro = form.cleaned_data['numero_interro'],periode=form.cleaned_data['periode']).exists():
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                numero_interro = form.cleaned_data['numero_interro']
                messages.error(request, f"Les details en {classe} cours {cours} pour {numero_interro} existe déjà.")
                return redirect('profile')
            else:
                form.save()
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                numero_interro = form.cleaned_data['numero_interro']
                messages.success(request, f"Les details de la {classe} {cours} ont été modifie avec succées !.")
                return redirect('profile')
    else:
        form = modifie_detail_interrosForm(instance=details)
    return render(request, 'base/modifie.html',context={'form':form})

@login_required
def ajouter_detail_examens(request):
    if request.method == 'POST':
        form = Ajouter_detail_examens(request.POST, user=request.user)
        if form.is_valid():
            if Detail_examens.objects.filter(classe=form.cleaned_data['classe'],cours=form.cleaned_data['cours'],examen = form.cleaned_data['examen'],semestre=form.cleaned_data['semestre']).exists():
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                examen = form.cleaned_data['examen']
                messages.error(request, f"Les details en {classe} cours {cours} pour {examen} existe déjà.")
                return redirect('profile')
            else:
                examen = form.save(commit=False)
                examen.professeur = request.user #ON ASSIGNE LE PROF CONNECTER AU CHAMP PROFESSEUR.
                examen.save()
                classe=form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                messages.success(request, f"Les details de la {classe} {cours} ont été ajouté avec succées !.")
                return redirect('profile')
    else :
        form = Ajouter_detail_examens(user=request.user)
    return render(request, 'base/ajouter_un_eleve.html', context={'form':form})

@login_required
def modifie_detail_examens(request,id):
    details = Detail_examens.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_detail_examensForm(request.POST, instance=details)
        if form.is_valid():
            if Detail_examens.objects.filter(classe=form.cleaned_data['classe'],cours=form.cleaned_data['cours'],examen = form.cleaned_data['examen'],semestre=form.cleaned_data['semestre']).exists():
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                examen = form.cleaned_data['examen']
                messages.error(request, f"Les details en {classe} cours {cours} pour {examen} existe déjà.")
                return redirect('profile')
            else:
                form.save()
                classe = form.cleaned_data['classe']
                cours = form.cleaned_data['cours']
                examen = form.cleaned_data['examen']
                messages.success(request, f"Les details de la {classe} {cours} ont été modifie avec succées !.")
                return redirect('profile')
    else:
        form = modifie_detail_examensForm(instance=details)
    return render(request, 'base/modifie.html',context={'form':form})



###          <----------------------------------------------------------------------------------->
###         <------------    VUE POUR LES FORMULAIRES D'AJOUER ET MODIFIER LE COMPTABLE ---------->        
###          <------------------------------------------------------------------------------------>

@seul_prefet
@login_required
def ajouter_un_comptable(request):
    if request.method == 'POST' :
        form = comptable_permitionsForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(comptable=form.cleaned_data['comptable']).exists():
                messages.error(request,"Désolé, il existe déjà un comptable.")
                return redirect('comptable')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                messages.success(request, f"{professeur} est le comptable de l'école !.")
                return redirect('comptable')
    else:
        form = comptable_permitionsForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def modifier_le_comptable(request,id):
    comptable = Permitions.objects.get(id=id)
    if request.method == 'POST':
        form = modifier_le_comptableForm(request.POST, instance=comptable)
        if form.is_valid():
            form.save()
            messages.success(request, "Vous avais modifié le comptable avec success !.")
            return redirect('comptable')
    else:
        form = modifier_le_comptableForm(instance=comptable)
    return render(request, 'base/modifie.html',context={'form':form})


###          <----------------------------------------------------------------------------------->
###       <------------    VUE POUR LES FORMULAIRES D'AJOUTER ET SUPRIMER DES PERMITIONS  ---------->        
###          <------------------------------------------------------------------------------------>

@seul_prefet
@login_required
def suprimer_utilisateur(request, id):
    if request.method == 'POST':
        permitions = CustomUser.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('utilisateurs'))

@seul_prefet
@login_required
def donner_des_permitions_pour_7eme(request):
    if request.method == 'POST' :
        form = donner_des_permitions_7emeForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_7eme')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_7eme')
    else:
        form = donner_des_permitions_7emeForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_7eme(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_7eme'))

@seul_prefet
@login_required
def donner_des_permitions_pour_8eme(request):
    if request.method == 'POST' :
        form = donner_des_permitions_8emeForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_8eme')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_8eme')
    else:
        form = donner_des_permitions_8emeForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_8eme(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_8eme'))

@seul_prefet
@login_required
def donner_des_permitions_pour_1ere_sc(request):
    if request.method == 'POST' :
        form = donner_des_permitions_1ere_scForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_1ere_sc')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_1ere_sc')
    else:
        form = donner_des_permitions_1ere_scForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_1ere_sc(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_1ere_sc'))

@seul_prefet
@login_required
def donner_des_permitions_pour_1ere_cg(request):
    if request.method == 'POST' :
        form = donner_des_permitions_1ere_cgForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_1ere_cg')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_1ere_cg')
    else:
        form = donner_des_permitions_1ere_cgForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_1ere_cg(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_1ere_cg'))

@seul_prefet
@login_required
def donner_des_permitions_pour_2eme_sc(request):
    if request.method == 'POST' :
        form = donner_des_permitions_2eme_scForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_2eme_sc')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_2eme_sc')
    else:
        form = donner_des_permitions_2eme_scForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_2eme_sc(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_2eme_sc'))

@seul_prefet
@login_required
def donner_des_permitions_pour_2eme_cg(request):
    if request.method == 'POST' :
        form = donner_des_permitions_2eme_cgForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_2eme_cg')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_2eme_cg')
    else:
        form = donner_des_permitions_2eme_cgForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_2eme_cg(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_2eme_cg'))

@seul_prefet
@login_required
def donner_des_permitions_pour_3eme_sc(request):
    if request.method == 'POST' :
        form = donner_des_permitions_3eme_scForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_3eme_sc')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_3eme_sc')
    else:
        form = donner_des_permitions_3eme_scForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_3eme_sc(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_3eme_sc'))

@seul_prefet
@login_required
def donner_des_permitions_pour_3eme_cg(request):
    if request.method == 'POST' :
        form = donner_des_permitions_3eme_cgForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_3eme_cg')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_3eme_cg')
    else:
        form = donner_des_permitions_3eme_cgForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_3eme_cg(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_3eme_cg'))

@seul_prefet
@login_required
def donner_des_permitions_pour_4eme_sc(request):
    if request.method == 'POST' :
        form = donner_des_permitions_4eme_scForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_4eme_sc')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_4eme_sc')
    else:
        form = donner_des_permitions_4eme_scForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_4eme_sc(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_4eme_sc'))

@seul_prefet
@login_required
def donner_des_permitions_pour_4eme_cg(request):
    if request.method == 'POST' :
        form = donner_des_permitions_4eme_cgForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(cours=form.cleaned_data['cours'],classe=form.cleaned_data['classe']).exists():
                messages.error(request, "Cet permition existe déjà dans cet classe !.")
                return redirect('permition_4eme_cg')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                cours = form.cleaned_data['cours']
                classe = form.cleaned_data['classe']
                messages.success(request, f"{professeur} enseigne le cours {cours} en  {classe} !.")
                return redirect('permition_4eme_cg')
    else:
        form = donner_des_permitions_4eme_cgForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_permition_4eme_cg(request, id):
    if request.method == 'POST':
        permitions = Permitions.objects.get(pk=id)
        permitions.delete()
    return HttpResponseRedirect(reverse('permition_4eme_cg'))


###          <----------------------------------------------------------------------------------->
###        <------------   VUE POUR LES FORMULAIRES D'AJOUTER ET SUPRIMER LES TITULAIREs  ---------->        
###          <------------------------------------------------------------------------------------>

@seul_prefet
@login_required
def ajouter_un_titulaire(request):
    if request.method == 'POST' :
        form = ajouter_un_titulaireForm(request.POST)
        if form.is_valid():
            if Permitions.objects.filter(classe=form.cleaned_data['classe'],titulaire=True).exists():
                classe = form.cleaned_data['classe']
                messages.error(request, f"Il existe déjà un titulaire en {classe}.")
                return redirect('titulaire')
            if Permitions.objects.filter(professeur=form.cleaned_data['professeur'],titulaire=True).exists():
                professeur = form.cleaned_data['professeur']
                messages.error(request, f"{professeur} est déjà titulaire.")
                return redirect('titulaire')
            else:
                form.save()
                professeur = form.cleaned_data['professeur']
                classe = form.cleaned_data['classe']
                messages.success(request, f"le {professeur} est maintenant le titulaire de {classe} !.")
                return redirect('titulaire')
    else:
        form = ajouter_un_titulaireForm()
    return render(request, 'base/donner_des_prmitions.html', context={'form':form})

@seul_prefet
@login_required
def suprimer_ce_titulaire(request, id):
    if request.method == 'POST':
        titulaire = Permitions.objects.get(pk=id)
        titulaire.delete()
    return HttpResponseRedirect(reverse('titulaire'))





###          <----------------------------------------------------------------------------------->
###        <------------    VUE POUR LES FORMULAIRES D'AJOUER ET MODIFIER LES PAIEMENTS  ---------->        
###          <------------------------------------------------------------------------------------>

@seul_comptable
@login_required
def frais_scolaire_a_payer(request):
    if request.method == 'POST':
        form = frais_a_payerForm(request.POST)
        if form.is_valid():
            if Frais_a_payer.objects.filter(montant=form.cleaned_data['montant'],semestre=form.cleaned_data['semestre']).exists():
                semestre = form.cleaned_data['semestre']
                messages.error(request, f"Le frais scolaire pour la {semestre} est déjà enregistré dans le systeme.")
                return redirect('frais_a_payer')
            else:
                form.save()
                messages.success(request, "Le frais scolaire est enregistré avec succèss !.")
                return redirect('frais_a_payer')
    else :
        form = frais_a_payerForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_a_payer(request,id):
    eleve = Frais_a_payer.objects.get(id=id)
    if request.method == 'POST':
        form = modifie_frais_scolaire_a_payerForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            semestre = form.cleaned_data['semestre']
            messages.success(request, f"Le frais scolaire pour la {semestre} a étè modifié avec succèss !.")
            return redirect('frais_a_payer')
    else:
        form = modifie_frais_scolaire_a_payerForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})






@seul_comptable
@login_required
def frais_scolaires_7eme(request):
    if request.method == 'POST':
        form = frais_scolaire_7emeForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_7eme_annee')
            else:
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_7eme_annee')
    else :
        form = frais_scolaire_7emeForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_7eme(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_7eme_annee')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_8eme(request):
    if request.method == 'POST':
        form = frais_scolaire_8emeForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_8eme_annee')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_8eme_annee')
    else :
        form = frais_scolaire_8emeForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_8eme(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_8eme_annee')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_1ere_sc(request):
    if request.method == 'POST':
        form = frais_scolaire_1ere_scForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_1ere_SC')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_1ere_SC')
    else :
        form = frais_scolaire_1ere_scForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_1ere_sc(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_1ere_SC')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_1ere_cg(request):
    if request.method == 'POST':
        form = frais_scolaire_1ere_cgForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_1ere_CG')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_1ere_CG')
    else :
        form = frais_scolaire_1ere_cgForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_1ere_cg(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_1ere_CG')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_2eme_sc(request):
    if request.method == 'POST':
        form = frais_scolaire_2eme_scForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_2eme_SC')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_2eme_SC')
    else :
        form = frais_scolaire_2eme_scForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_2eme_sc(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_2eme_SC')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_2eme_cg(request):
    if request.method == 'POST':
        form = frais_scolaire_2eme_cgForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_2eme_CG')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_2eme_CG')
    else :
        form = frais_scolaire_2eme_cgForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_2eme_cg(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_2eme_CG')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_3eme_sc(request):
    if request.method == 'POST':
        form = frais_scolaire_3eme_scForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_3eme_SC')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_3eme_SC')
    else :
        form = frais_scolaire_3eme_scForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_3eme_sc(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_3eme_SC')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_3eme_cg(request):
    if request.method == 'POST':
        form = frais_scolaire_3eme_cgForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_3eme_CG')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_3eme_CG')
    else :
        form = frais_scolaire_3eme_cgForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_3eme_cg(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_3eme_CG')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_4eme_sc(request):
    if request.method == 'POST':
        form = frais_scolaire_4eme_scForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_4eme_SC')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_4eme_SC')
    else :
        form = frais_scolaire_4eme_scForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_4eme_sc(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_4eme_SC')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})

@seul_comptable
@login_required
def frais_scolaires_4eme_cg(request):
    if request.method == 'POST':
        form = frais_scolaire_4eme_cgForm(request.POST)
        if form.is_valid():
            if Frais_scolaire.objects.filter(eleve=form.cleaned_data['eleve'],semestre=form.cleaned_data['semestre']).exists():
                eleve = form.cleaned_data['eleve']
                messages.error(request, f"L'élève {eleve} a déjà payé !.")
                return redirect('frais_scolaires_4eme_CG')
            else :
                form.save()
                eleve=form.cleaned_data['eleve']
                messages.success(request, f"Le paiément de {eleve} a été enregistre avec succées !.")
                return redirect('frais_scolaires_4eme_CG')
    else :
        form = frais_scolaire_4eme_cgForm()
    return render(request,'base/ajouter_les_paiement.html', context={'form':form})

@seul_comptable
@login_required
def modifie_frais_scolaire_4eme_cg(request,eleve_id):
    eleve = Frais_scolaire.objects.get(semestre__active=True,eleve_id=eleve_id)
    if request.method == 'POST':
        form = modifie_frais_des_eleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            eleve = form.cleaned_data['eleve']
            messages.success(request, f"Le paiément de {eleve} a étè modifié avec succéss !.")
            return redirect('frais_scolaires_4eme_CG')
    else:
        form = modifie_frais_des_eleveForm(instance=eleve)
    return render(request,'base/modifie.html',context={'form':form})



###          <----------------------------------------------------------------------------------->
###              <------------    VUE QUI GENERE LES PDF DES LISTES DE ELEVES.  ---------->        
###          <------------------------------------------------------------------------------------>


def header_footer(canvas, doc):
    canvas.saveState()

# 🔹 EN-TÊTE
    canvas.setFont("Helvetica", 10)
    canvas.drawString(1*cm, 20.5*cm, "SYSTÈME DE GESTION SCOLAIRE")

    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(
        28*cm,
        20.5*cm,
        f"Date le: {datetime.now().strftime('%d/%m/%Y')}"
    )

    canvas.line(1*cm, 20.2*cm, 28*cm, 20.2*cm)

    canvas.restoreState()


def liste_des_eleves_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="liste des eleves.pdf"'

    pdf = SimpleDocTemplate(
        response,
        pagesize=landscape(A4),
        leftMargin=1*cm,
        rightMargin=1*cm,
        topMargin=2.5*cm,
        bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

# ANNÉE SCOLAIRE ACTIVE
    try:
        annee_active = Annee_scolaire.objects.get(active=True)
    except Annee_scolaire.DoesNotExist:
        return HttpResponse(
            "Aucune année scolaire active définie.",
            status=400
        )

# LOGO + TITRE
    logo_path = os.path.join(settings.BASE_DIR, 'static/img/Learnwithme.jpg')
    logo = Image(logo_path, 3*cm, 3*cm) if os.path.exists(logo_path) else ""

    header = Table(
        [[logo, Paragraph("<b>LISTE DES ÉLÈVES DU CSC DE KIGOMA</b>", styles['Title'])]],
        colWidths=[2*cm, 20*cm]
    )
    header.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (1,0), 'CENTER'),
    ]))
    elements.append(header)
    elements.append(Spacer(1, 10))

    elements.append(Paragraph( "<b>Voici les élèves enregistrés</b>", ParagraphStyle( name="center", alignment=1, fontSize=11 ) ))
    
    elements.append(Paragraph(
        f"<b>Année scolaire :</b> {annee_active.nom}",
        styles['Normal']
    ))

    elements.append(Spacer(1, 6))

# Barre bleue
    elements.append(Table(
        [[""]],
        colWidths=[28*cm],
        rowHeights=[0.14*cm],
        style=[('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#0B5ED7"))]
    ))

    elements.append(Spacer(1, 10))

# ÉLÈVES FILTRÉS
    eleves = Tous_les_eleves.objects.filter(
        annee_scolaire=annee_active
    )

    data = [[
        "N°", "Nom", "Postnom", "Prénom", "Sexe", "Date Naiss.", "Lieu", "Nationnalité", "Habite à", "Téléphone", "Classe"
    ]]

    for i, eleve in enumerate(eleves, start=1):
        data.append([
            i,
            eleve.nom.upper(),
            eleve.postnom.upper(),
            eleve.prenom.capitalize(),
            eleve.get_sexe_display(),
            eleve.date_de_naissance.strftime('%d/%m/%Y'),
            eleve.lieu_de_naissance.capitalize(),
            eleve.nationnaliter.capitalize(),
            eleve.habite.capitalize(),
            eleve.numero,
            eleve.classe
        ])

    col_widths = [ 1.2*cm, 3*cm, 3*cm, 3*cm, 1.8*cm, 2.5*cm, 3*cm, 3*cm, 3*cm, 3*cm, 2.5*cm ] 
    table = Table(data, colWidths=col_widths, repeatRows=1) 
    table.setStyle(TableStyle([ ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0B5ED7")), 
                               ('TEXTCOLOR', (0,0), (-1,0), colors.white), 
                               ('GRID', (0,0), (-1,-1), 0.5, colors.grey), ('ALIGN', (0,0), (-1,-1), 'CENTER'), 
                               ('FONTSIZE', (0,1), (-1,-1), 10), ])) 
    elements.append(table) 
    elements.append(Spacer(1, 15))

# TOTAL
    elements.append(Paragraph(
        f"<b>Nombre total des élèves :</b> {eleves.count()}",
        styles['Normal']
    ))

    elements.append(Spacer(1, 30))

# SIGNATURE + CACHET
    signature = Table(
        [["Proviseur", "", "Cachet & Signature"]],
        colWidths=[8*cm, 6*cm, 8*cm]
    )

    signature.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 40),
    ]))

    elements.append(signature)

    pdf.build(
        elements,
        onFirstPage=header_footer
    )

    return response



