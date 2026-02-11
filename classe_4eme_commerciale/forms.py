from django import forms
from base.models import Ajouter_les_notes,Tous_les_eleves,Periode,Cours,Semestre,Ajouter_les_notes_pour_examens,Annee_scolaire


 ##   <--------- """  LES FORMULAIRES POURS AJOUTER ET MODIFIER LES NOTES POUR LES PERIODES """  ----------> ###
class modifie_notes_d_un_eleve_4eme_cg_Form(forms.ModelForm):
    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','interro_1','interro_2','interro_3','interro_4']
        widgets = {'interro_1':forms.NumberInput(attrs={'class':'form-control'}),
                   'interro_2':forms.NumberInput(attrs={'class':'form-control'}),
                   'interro_3':forms.NumberInput(attrs={'class':'form-control'}),
                   'interro_4':forms.NumberInput(attrs={'class':'form-control'}),
                   }
    def __init__(self, *args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['eleve'].disabled=True

class Ajouter_notes_religion_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="religion"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_correspondance_com_francais_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="correspondance com.Français"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_correspondance_com_anglais_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="correspondance com.Anglais"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_deontologie_professionnelle_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="deontologie professionnelle"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_e_v_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education à la vie"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_e_c_m_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education civique et morale"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_education_physique_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education physique"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_finances_publique_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="finances publique"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_fiscalite_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="fiscalite"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_activites_complementaires_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="activites complementaires"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']   

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)    

class Ajouter_notes_droit_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="droit"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_economic_de_developpement_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="economic de developpement"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_math_generale_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="math generale"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_organisation_des_entreprises_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="organisation des entreprises"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_anglais_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="anglais"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_comptabilite_analytique_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="comptabilite analytique"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_francais_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="français"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_informatique_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="informatique"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_comptabilite_generale_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="comptabilite generale"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_pratique_professionnelle_4eme_cg_Form(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="pratique professionnelle"),widget=forms.Select(attrs={'class':'form-control'}))
    periode = forms.ModelChoiceField(queryset=Periode.objects.filter(active=True),label="Période",widget=forms.Select(attrs={'class':'form-control'}))
    interro_1 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 1ere interro'}),label="Intérro n°1",required=False)
    interro_2 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 2eme interro'}),label="Intérro n°2",required=False)
    interro_3 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 3eme interro'}),label="Intérro n°3",required=False)
    interro_4 = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point de la 4eme interro'}),label="Intérro n°4",required=False)

    class Meta:
        model = Ajouter_les_notes
        fields = ['eleve','cours','periode','interro_1','interro_2','interro_3','interro_4']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

##   <--------- """  LES FORMULAIRES POURS AJOUTER ET MODIFIER LES NOTES POUR LES EXAMENS """  ----------> ###



class modifie_notes_d_un_eleve_4eme_cg_Form_pour_examens(forms.ModelForm):
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','semestre','note_de_eleve']
        widgets = {'eleve':forms.Select(attrs={'class':'form-contro'}),
                   'semestre':forms.Select(attrs={'class':'form-control'}),
                   'note_de_eleve':forms.NumberInput(attrs={'class':'form-control'}),
                   }
    def __init__(self, *args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['eleve'].disabled=True

        #ICI ON RECUPERE QUE LES EEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['semestre'].queryset = Semestre.objects.filter(annee_scolaire=annee_scolaire)

class Ajouter_notes_religion_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="religion"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_correspondance_com_francais_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="correspondance com.Français"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_correspondance_com_anglais_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="correspondance com.Anglais"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_deontologie_professionnelle_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="deontologie professionnelle"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_e_v_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education à la vie"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_e_c_m_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education civique et morale"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_education_physique_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="education physique"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_finances_publique_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="finances publique"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_fiscalite_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="fiscalite"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_activites_complementaires_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="activites complementaires"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']     

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_droit_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="droit"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_economic_de_developpement_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="economic de developpement"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_math_generale_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="math generale"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_organisation_des_entreprises_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="organisation des entreprises"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_anglais_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="anglais"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_comptabilite_analytique_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="comptabilite analytique"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_francais_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="français"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_informatique_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="informatique"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_comptabilite_generale_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="comptabilite generale"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)

class Ajouter_notes_pratique_professionnelle_4eme_cg_Form_pour_examens(forms.ModelForm):
    eleve = forms.ModelChoiceField(queryset=Tous_les_eleves.objects.filter(classe__nom="4eme annee CG"),label="Eleve",widget=forms.Select(attrs={'class':'form-control'}))
    cours = forms.ModelChoiceField(queryset=Cours.objects.filter(nom="pratique professionnelle"),widget=forms.Select(attrs={'class':'form-control'}))
    semestre = forms.ModelChoiceField(queryset=Semestre.objects.filter(active=True),label="Semestre",widget=forms.Select(attrs={'class':'form-control'}))
    note_de_eleve = forms.DecimalField(max_digits=10,decimal_places=2,widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Entrer le point'}),label="Note d'examen",required=False)
   
    class Meta:
        model = Ajouter_les_notes_pour_examens
        fields = ['eleve','cours','semestre','note_de_eleve']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        #ICI ON RECUPERE QUE LES ELEVES DE L'ANNEE SCOLAIRE ACTIVE
        try:
            annee_scolaire = Annee_scolaire.objects.get(active=True)
        except Annee_scolaire.DoesNotExist:
            annee_scolaire = None
        if annee_scolaire :
            self.fields['eleve'].queryset = Tous_les_eleves.objects.filter(classe__nom="4eme annee CG",annee_scolaire=annee_scolaire)



