from django import forms
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm,PasswordChangeForm
from base.models import Annee_scolaire, Classe,Tous_les_eleves,Periode,Semestre,Frais_a_payer,Frais_scolaire,CustomUser,Cours,Permitions,Detail_examens,Detail_interros

#Crée de formulaire .
class inscriptionForm(UserCreationForm):
    username = forms.CharField(label="Nom d'utilisateur",widget=forms.TextInput(attrs={'class':'form-control','placeholder':"(ex:David45)"}))
    first_name = forms.CharField(label="Nom",widget=forms.TextInput(attrs={'class':'form-control','placeholder':"Entrer votre nom"}))
    last_name = forms.CharField(label="Postnom",widget=forms.TextInput(attrs={'class':'form-control','placeholder':"Entrer votre postnom"}))
    prenom = forms.CharField(label="Prénom",widget=forms.TextInput(attrs={'class':'form-control','placeholder':"Entrer votre prénom"}))
    numero = forms.CharField(widget=forms.NumberInput(attrs={'class':'form-control','placeholder':"Entrer votre numéro (ex:1234567...)"}),label="Numéro de télephone")
    address = forms.CharField(label="Adresse",widget=forms.TextInput(attrs={'class':'form-control','placeholder':"Lieu où tu habite"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'type':'email','class':'form-control','placeholder':"Entrer votre email"}))
    password1 = forms.CharField(label="Mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':"Entrer le mot de passe"}))
    password2 = forms.CharField(label="Confirmer le mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':"Confirmer votre mot de passe"}))

    class Meta:
        model = CustomUser
        fields = ['username','first_name','last_name','prenom','numero','address','email','profession','image_de_profil','password1','password2']
        widgets = {
            'profession':forms.Select(attrs={'class':'form-control'}),
            'image_de_profil':forms.FileInput(attrs={'type':'file','class':'form-control','accept':'image/*'}),
        }
        labels = {'username':"Nom d'utilisateur",'first_name':"Nom",'last_name':"Postnom"}

    def clean_profession(self):
        profession = self.cleaned_data.get('profession')
        if profession == 'prefet':
            if CustomUser.objects.filter(profession='prefet').exists():
                raise ValidationError("Désolé, il existe déjà un préfet dans le système.")
        if profession == 'professeur':
            count_profs = CustomUser.objects.filter(profession='professeur').count()
            if count_profs >= 16:
                raise ValidationError("La limite d'utilisateur est atteinte.")
        return profession

class modifie_profileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username','first_name','last_name','prenom','numero','address','email']
        labels = {'username':"Nom d'utilisateur",'first_name':"Nom",'last_name':"Postnom",'prenom':"Prénom",'address':"Adresse"}
        widgets = {
                   'username':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'first_name':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'last_name':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'prenom':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'numero':forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'address':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'email':forms.EmailInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
        }



#FORMULAIRE POUR CHANGER LE MOT DE PASSE.
class Changer_le_mot_de_passeForm(PasswordChangeForm):
    old_password = forms.CharField(label="Ancien mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control','style':'width:300px;'}))
    new_password1 = forms.CharField(label="Nouveau mot de passe",widget=forms.PasswordInput(attrs={'class':'form-control','style':'width:300px;'}))
    new_password2 = forms.CharField(label="Confirmez",widget=forms.PasswordInput(attrs={'class':'form-control','style':'width:300px;'}))

class email_pour_changer_mot_de_passe(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control','placeholder':'Entrez votre email'}))

class Nouveau_mot_de_passe(forms.Form):
    new_password1 = forms.CharField(
        label="Nouveau mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nouveau mot de passe.'
        }),
        validators=[validate_password]
    )

    new_password2 = forms.CharField(
        label="Confirmez",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmer le mot de passe.'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("new_password1")
        password2 = cleaned_data.get("new_password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Les mots de passe ne correspondent pas.")

        return cleaned_data



class Ajouter_un_eleve(forms.ModelForm):
    nom = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    postnom = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    prenom = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),required=False)
    date_de_naissance = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    nationnaliter = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    lieu_de_naissance = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    habite = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    numero = forms.CharField(widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    annee_scolaire = forms.ModelChoiceField(queryset=Annee_scolaire.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    class Meta :
        model = Tous_les_eleves
        fields = '__all__'
        widgets = {'sexe':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'})}

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_naissance'].input_formats=['%d/%m/%Y','%Y-%m-%d']

#  ======================= ON CONVERTIR LES DONNER EN MAJUSCULA(UPPPER) et CAPITALIZE =================================
    def clean_nom(self):
        nom = self.cleaned_data.get('nom')
        return nom.upper()

    def clean_postnom(self):
        postnom = self.cleaned_data.get('postnom')
        return postnom.upper()
    
    def clean_prenom(self):
        prenom = self.cleaned_data.get('prenom')
        return prenom.capitalize()
    
    def clean_nationnaliter(self):
        nationnaliter = self.cleaned_data.get('nationnaliter')
        return nationnaliter.capitalize()
    
    def clean_lieu_de_naissance(self):
        lieu_de_naissance = self.cleaned_data.get('lieu_de_naissance')
        return lieu_de_naissance.capitalize()
    
    def clean_habite(self):
        habite = self.cleaned_data.get('habite')
        return habite.capitalize()

class modifie_un_eleve_form(forms.ModelForm):
    class Meta:
        model = Tous_les_eleves
        fields = '__all__'
        widgets = {
                   'nom':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'postnom':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'prenom':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'date_de_naissance':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   'nationnaliter':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'lieu_de_naissance':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'habite':forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'numero':forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'sexe':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'classe':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
                   'annee_scolaire':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'})
                   }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_naissance'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class Cree_une_annee_scolaire(forms.ModelForm):
    nom = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_debut = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    date_fin = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    active = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}),required=False)
    class Meta :
        model = Annee_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_debut'].input_formats=['%d/%m/%Y','%Y-%m-%d']
        self.fields['date_fin'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class modifie_une_annee_scolaireForm(forms.ModelForm):
    class Meta:
        model = Annee_scolaire
        fields = ['nom','date_debut','date_fin','active']
        widgets = {
                   'nom':forms.TextInput(attrs={'class':'form-control'}),
                   'date_debut':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   'date_fin':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   'active':forms.CheckboxInput(attrs={'class':'form-check-input'}),
                   }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_debut'].input_formats=['%d/%m/%Y','%Y-%m-%d']
        self.fields['date_fin'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class Cree_une_semestre(forms.ModelForm):
    annee_scolaire = forms.ModelChoiceField(queryset=Annee_scolaire.objects.filter(active=True),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_debut = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    date_fin = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    active = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}),required=False)
    class Meta :
        model = Semestre
        fields = ['annee_scolaire','nom','date_debut','date_fin','active']
        widgets = {'nom':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'})}

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_debut'].input_formats=['%d/%m/%Y','%Y-%m-%d']
        self.fields['date_fin'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class modifie_une_semestreForm(forms.ModelForm):
    class Meta:
        model = Semestre
        fields = ['annee_scolaire','nom','date_debut','date_fin','active']
        widgets = {'annee_scolaire':forms.Select(attrs={'class':'form-control'}),
                   'nom':forms.Select(attrs={'class':'form-control'}),
                   'date_debut':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   'date_fin':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   'active':forms.CheckboxInput(attrs={'class':'form-check-input'}),
                   }

class Cree_une_periode(forms.ModelForm):
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_debut = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    date_fin = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    active = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}),required=False)
    class Meta:
        model = Periode
        fields = '__all__'
        widgets = {'nom':forms.Select(attrs={'class':'form-control'})}

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_debut'].input_formats=['%d/%m/%Y','%Y-%m-%d']
        self.fields['date_fin'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class modifie_une_periodeForm(forms.ModelForm):
    class Meta:
        model = Periode
        fields = ['semestre','nom','date_debut','date_fin','active']
        widgets = {'semestre':forms.TextInput(attrs={'class':'form-control'}),
                   'nom':forms.TextInput(attrs={'class':'form-control'}),
                   'date_debut':forms.DateInput(format='%Y-%m-%d',attrs={'class':'form-control'}),
                   'date_fin':forms.DateInput(format='%Y-%m-%d',attrs={'class':'form-control'}),
                   'active':forms.DateInput(attrs={'class':'form-control'}),
                   }

###   ----------------------------------------------------------------------------------------------------------------
###   <================================ FORMULAIRE POUR LES FRAIS SCOLAIRES ==========================================>
###   ----------------------------------------------------------------------------------------------------------------
class modifie_frais_des_eleveForm(forms.ModelForm):
    class Meta:
        model = Frais_scolaire
        fields = '__all__'
        widgets = {"eleve":forms.Select(attrs={'class':'form-control'}),
                   "frais":forms.Select(attrs={'class':'form-control'}),
                   "montant_payer":forms.NumberInput(attrs={'class':'form-control'}),
                   "date_de_paiement":forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control'}),
                   "semestre":forms.Select(attrs={'class':'form-control'}),
                   }
        labels = {'montant_payer':"Montant"}
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class frais_scolaire_7emeForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="7eme annee"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="7eme annee",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_8emeForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="8eme annee"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="8eme annee",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_1ere_scForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="1ere annee SC"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="1ere annee SC",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_1ere_cgForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="1ere annee CG"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="1ere annee CG",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_2eme_scForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="2eme annee SC"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="2eme annee SC",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_2eme_cgForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="2eme annee CG"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="2eme annee CG",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_3eme_scForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="3eme annee SC"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="3eme annee SC",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_3eme_cgForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="3eme annee CG"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="3eme annee CG",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_4eme_scForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee SC"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee SC",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class frais_scolaire_4eme_cgForm(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Elève",widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    frais = forms.ModelChoiceField(queryset=Frais_a_payer.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    montant_payer = forms.DecimalField(label="Montant",max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    date_de_paiement = forms.DateField(widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}))
    
    class Meta:
        model = Frais_scolaire
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['date_de_paiement'].input_formats=['%d/%m/%Y','%Y-%m-%d']

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

###   ----------------------------------------------------------------------------------------------------------------
###   <================================ FORMULAIRE POUR COMPTABLE ==========================================>
###   ----------------------------------------------------------------------------------------------------------------

class comptable_permitionsForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    comptable = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}))

    class Meta:
        model = Permitions
        fields = ['professeur','comptable']

class modifier_le_comptableForm(forms.ModelForm):
    class Meta:
        model = Permitions
        fields = ['professeur','comptable']
        widgets = {
            'professeur':forms.Select(attrs={'class':'form-control'}),
            'comptable':forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}),
        }

###   ----------------------------------------------------------------------------------------------------------------
###   <================================ FORMULAIRE POUR LES PERMITIONS ==========================================>
###   ----------------------------------------------------------------------------------------------------------------

class donner_des_permitions_7emeForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="7eme annee"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['algebre','arthmetique','geometrie','statistique','anatomie','botanique','zoologie','science physique','informatique','technologie','anglais','français',
        'education à la vie','education civique et morale','geographie','histoire','dessin','musique','education physique']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']
        
class donner_des_permitions_8emeForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="8eme annee"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['algebre','arthmetique','geometrie','statistique','anatomie','botanique','zoologie','science physique','informatique','technologie','anglais','français'
                        ,'education à la vie','education civique et morale','geographie','histoire','dessin','musique','education physique']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_1ere_scForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="1ere annee SC"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['algebre,stat et analyse','geometrie et trigonometrie','dessin scientifique','biologie generale','microbiologie','geologie','chimie','physique','informatique'
                        ,'anglais','français','education à la vie','education civique et morale','geographie','histoire','sociologie africaine','religion','education physique']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_1ere_cgForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="1ere annee CG"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','education civique et morale','education physique','droit civil','geographie economique',
                        'math generale','math financiere','fiscalite',"correspondance com.Français","correspondance com.Anglais",
                        'docom','anglais','français','informatique','comptabilite']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_2eme_scForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="2eme annee SC"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['algebre et analyse','geometrie et trigonometrie','dessin scientifique','statistique','biologie generale','economie politique','microbiologie','geologie','chimie','physique','informatique'
                        ,'anglais','français','education à la vie','education civique et morale','geographie','histoire','religion','education physique']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_2eme_cgForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="2eme annee CG"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','education civique et morale','education physique','droit civil','geographie economique',
                        'math generale','math financiere','fiscalite',"correspondance com.Français","correspondance com.Anglais",
                        'docom','anglais','français','informatique','comptabilite']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_3eme_scForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="3eme annee SC"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','education à la vie','education civique et morale','informatique','education physique',
                        'geographie','histoire','esthetique','anglais','biologie','chimie','physique','français','mathematiques']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_3eme_cgForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="3eme annee CG"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','education à la vie','education civique et morale','education physique','droit','geographie economique','activites complementaires',
                        'math generale','math financiere','fiscalite',"correspondance com.Français","correspondance com.Anglais",
                        'docom','anglais','français','informatique','comptabilite']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_4eme_scForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="4eme annee SC"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','education à la vie','education civique et morale','informatique','education physique','geographie','histoire','philosophie',
                        'anglais','biologie','chimie','physique','français','mathematiques']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

class donner_des_permitions_4eme_cgForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.filter(nom="4eme annee CG"),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom__in=['religion','correspondance com.Anglais','correspondance com.Français','deontologie professionnelle','finances publique',
                        'fiscalite','education à la vie','education civique et morale','education physique','geographie economique','activites complementaires',
                        'math generale','droit','economic de developpement','organisation des entreprises','anglais','français','informatique','comptabilite analytique',
                        'comptabilite generale','pratique professionnelle']),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','cours']

###   ----------------------------------------------------------------------------------------------------------------
###   <================================ FORMULAIRE POUR AJOUTER UN TITULAIRE DE CLASSE ==========================================>
###   ----------------------------------------------------------------------------------------------------------------

class ajouter_un_titulaireForm(forms.ModelForm):
    professeur = forms.ModelChoiceField(queryset=CustomUser.objects.filter(profession__icontains="professeur"),widget=forms.Select(attrs={'class':'form-control'}))
    classe = forms.ModelChoiceField(queryset=Classe.objects.all(),widget=forms.Select(attrs={'class':'form-control'}))
    titulaire = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':'form-check-input','style':'width:100px; heigth:50px;'}))

    class Meta:
        model = Permitions
        fields = ['professeur','classe','titulaire']


class frais_a_payerForm(forms.ModelForm):
    montant = forms.DecimalField(max_digits=10,decimal_places=3,widget=forms.NumberInput(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.all(),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Frais_a_payer
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES SEMESTRE CREE DANS L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class modifie_frais_scolaire_a_payerForm(forms.ModelForm):
    class Meta:
        model = Frais_a_payer
        fields = '__all__'
        widgets = {
            'montant':forms.NumberInput(attrs={'class':'form-control'}),
            'semestre':forms.Select(attrs={'class':'form-control'}),

        }

class Ajouter_detail_interros(forms.ModelForm):
    classe = forms.ModelChoiceField(queryset=Classe.objects.all(),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    max_point = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    date = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Detail_interros
        fields = ['classe','cours','max_point','date','periode','numero_interro']
        widgets = {'numero_interro':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'})}

    def __init__(self,*args,**kwargs):
        user = kwargs.pop('user') #on recupere l'utilisateur connecter
        super(Ajouter_detail_interros,self).__init__(*args,**kwargs)
        self.fields['date'].input_formats=['%d/%m/%Y','%Y-%m-%d']


class modifie_detail_interrosForm(forms.ModelForm):
    class Meta:
        model = Detail_interros
        fields = ['classe','cours','max_point','date','periode','numero_interro']
        widgets = {
            'classe':forms.Select(attrs={'class':'form-control'}),
            'cours':forms.TextInput(attrs={'class':'form-control'}),
            'numero_interro':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
            'max_point':forms.NumberInput(attrs={'class':'form-control'}),
            'date':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}),
            'periode':forms.Select(attrs={'class':'form-control'}),

        }

class Ajouter_detail_examens(forms.ModelForm):
    classe = forms.ModelChoiceField(queryset=Classe.objects.all(),widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    max_point = forms.IntegerField(label="Points",widget=forms.NumberInput(attrs={'class':'form-control'}))
    date = forms.DateField(input_formats=['%d/%m/%Y','%Y-%m-%d'],widget=forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Detail_examens
        fields = ['classe','cours','max_point','date','semestre','examen']
        widgets = {'examen':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'})}

    def __init__(self,*args,**kwargs):
        user = kwargs.pop('user') #on recupere l'utilisateur connecter
        super(Ajouter_detail_examens,self).__init__(*args,**kwargs)
        self.fields['date'].input_formats=['%d/%m/%Y','%Y-%m-%d']

class modifie_detail_examensForm(forms.ModelForm):
    class Meta:
        model = Detail_examens
        fields = ['classe','cours','max_point','date','semestre','examen']
        widgets = {
            'classe':forms.Select(attrs={'class':'form-control'}),
            'cours':forms.TextInput(attrs={'class':'form-control'}),
            'examen':forms.Select(attrs={'class':'form-control','style':'width:300px; heigth:50px;'}),
            'max_point':forms.NumberInput(attrs={'class':'form-control'}),
            'date':forms.DateInput(format='%Y-%m-%d',attrs={'type':'date','class':'form-control','style':'width:300px; heigth:50px;'}),
            'semestre':forms.Select(attrs={'class':'form-control'}),

        }

    def __init__(self, *args,**kwargs):
        super().__init__(*args,**kwargs)
        #self.fields['eleve'].disabled=True

        #ICI ON RECUPERE QUE LES EEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

        


