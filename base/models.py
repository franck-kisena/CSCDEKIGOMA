from django.db import models
from datetime import timezone
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser,BaseUserManager
from django.db.models import Sum
from django.conf import settings


# Create your models here.
class MyUserManager(BaseUserManager):
    def create_user(self, email,password=None, **extra_fields):
        if not email:
            raise ValidationError("Vous dévais entrer un email")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self, email,password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        return self.create_user(email,password, **extra_fields)

class CustomUser(AbstractUser):
    SELECTIONNER_TON_ROLE = [('prefet',"Préfet"),('professeur',"Professeur")]
    username = models.CharField(max_length=45,unique=True,null=False,blank=False)
    first_name = models.CharField(max_length=100,blank=False)
    last_name = models.CharField(max_length=100,blank=False)
    prenom = models.CharField(max_length=100,blank=False)
    numero = models.CharField(max_length=10,blank=False,null=False)
    address = models.CharField(max_length=100)
    email = models.EmailField(unique=True,blank=False)
    profession = models.CharField(max_length=100,choices=SELECTIONNER_TON_ROLE)
    image_de_profil = models.ImageField(upload_to='media/',default='media/logo-small.png')

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ['username','prenom','numero']
    objects = MyUserManager()

    def has_perm(self, perm, obj = None):
        return True
    
    def has_module_perms(self, app_label):
        return True

    def __str__(self):
        return f"{self.get_profession_display()} {self.first_name} {self.last_name} {self.prenom}"
    
class Cours(models.Model):
    nom = models.CharField(max_length=60,blank=False,unique=True)

    def __str__(self):
        return f"{self.nom}"    

class Classe(models.Model):
    nom = models.CharField(max_length=15,unique=True)

    def __str__(self):
        return f"{self.nom}"
    
class Annee_scolaire(models.Model):
    nom = models.CharField(max_length=15,blank=False,unique=True)
    date_debut = models.DateField()
    date_fin = models.DateField()
    active = models.BooleanField(default=False)

    #UN SEUL ANNEE SCOLAIRE DOIT ETRE ACTIVE
    def save(self, *args, **kwargs):
        if self.active:
            Annee_scolaire.objects.filter(active=True).update(active=False)
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.nom}"
    
class Semestre(models.Model):
    SELECTIONNER = [('1ereSEMESTRE',"1ére Semestre"),('2emeSEMESTRE',"2éme Semestre")]
    nom = models.CharField(max_length=15,choices=SELECTIONNER)
    annee_scolaire = models.ForeignKey(Annee_scolaire,on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField()
    active = models.BooleanField(default=False)

    ##UN SEUL NOM DE SEMESTRE DANS UN ANNEE SCOLAIRE
    class Meta:
        unique_together = ('nom','annee_scolaire')

    #UN SEUL SEMESTRE DOIT ETRE ACTIVE
    def save(self, *args, **kwargs):
        if self.active:
            Semestre.objects.filter(active=True).update(active=False)
        super().save(*args,**kwargs)

    def __str__(self):
        return self.get_nom_display()

###dans la variable selectionner la 1ere nom va etre stocker dans la base de donneer et la 2eme nom se le nom qui va etre afficher grace à la fonction get_nom_display
class Periode(models.Model):
    SELECTIONNER = [('1erePERIODE',"1ére Période"),('2emePERIODE',"2éme Période"),('3emePERIODE',"3éme Période"),('4eme PERIODE',"4éme Période")]
    semestre = models.ForeignKey(Semestre,on_delete=models.CASCADE) 
    nom = models.CharField(max_length=20,choices=SELECTIONNER,blank=False,null=False)
    date_debut = models.DateField()
    date_fin = models.DateField()
    active = models.BooleanField(default=False)

    ##UN SEUL NOM DE PERIODE DANS UN SEMESTRE
    class Meta:
        unique_together = ('nom','semestre')

    #UN SEUL PERIODE DOIT ETRE ACTIVE
    def save(self, *args, **kwargs):
        if self.active:
            Periode.objects.filter(active=True).update(active=False)
        super().save(*args,**kwargs)
        
    def __str__(self):
       return self.get_nom_display()

class Tous_les_eleves(models.Model):
    SELECTIONNER = [('masculin',"M"),('femimin',"F")]
    nom = models.CharField(max_length=50,blank=False)
    postnom = models.CharField(max_length=50,blank=False)
    prenom = models.CharField(max_length=50,blank=True)
    date_de_naissance = models.DateField()
    nationnaliter = models.CharField(max_length=50)
    lieu_de_naissance = models.CharField(max_length=50)
    habite = models.CharField(max_length=50)
    numero = models.CharField(max_length=10)
    sexe = models.CharField(max_length=40,choices=SELECTIONNER)
    classe = models.ForeignKey(Classe,on_delete=models.CASCADE)
    annee_scolaire = models.ForeignKey(Annee_scolaire,on_delete=models.CASCADE)
    class Meta:
        ordering = ['-classe']

    def __str__(self):
        return f"{self.nom.upper()} {self.postnom.upper()} {self.prenom.capitalize()}"

class Frais_a_payer(models.Model):
    montant = models.DecimalField(max_digits=10,decimal_places=3)
    semestre = models.ForeignKey(Semestre,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.montant} Tsh pour la {self.semestre}"

class Frais_scolaire(models.Model):
    eleve = models.ForeignKey(Tous_les_eleves,on_delete=models.CASCADE)
    frais = models.ForeignKey(Frais_a_payer,on_delete=models.CASCADE)
    montant_payer = models.DecimalField(max_digits=10,decimal_places=3)
    date_de_paiement = models.DateField()
    semestre = models.ForeignKey(Semestre,on_delete=models.CASCADE)
    ##ON CALCUL LA TOTALITER DE PAIEMENT DE CHAQUE ELEVE .
    def total_payer(self):
        montant_deja_payer = Frais_scolaire.objects.filter(eleve=self.eleve,frais=self.frais).exclude(id=self.id).aggregate(Sum('montant_payer')) ['montant_payer__sum'] or 0
        return montant_deja_payer
    ##ICI ON RECUPERE LE RESTE A PAYER .
    def reste_a_payer(self):
        return self.frais.montant - self.montant_payer
    ##ICI ON BLOCQUE QUE LES ELEVES QU'IL PUISSE PAS DEPASSE LES MOTANT A PAYER. 
    def clean(self):
        #ICI ON VERIFIE SI LE MONTANT DEJA PAYER + LE MONTANT QUE L'UTLISATEUR PAYER EST SUPERIEUR A FRAIS SCOLAIRES(FRAIS_A_PAYER)
        if self.total_payer() + self.montant_payer > self.frais.montant :
            raise ValidationError("Le montant dépasse le frais à payer.")
    
    def __str__(self):
        return f"{self.eleve} {self.classe} {self.montant_payer} Tsh"

class Ajouter_les_notes(models.Model):
    eleve = models.ForeignKey(Tous_les_eleves, on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours,on_delete=models.CASCADE)
    periode = models.ForeignKey(Periode,on_delete=models.CASCADE)
    interro_1 = models.DecimalField(max_digits=5,decimal_places=1,null=True,blank=True)
    interro_2 = models.DecimalField(max_digits=5,decimal_places=1,null=True,blank=True)
    interro_3 = models.DecimalField(max_digits=5,decimal_places=1,null=True,blank=True)
    interro_4 = models.DecimalField(max_digits=5,decimal_places=1,null=True,blank=True)

    def total(self):
        total = [
            self.interro_1,
            self.interro_2,
            self.interro_3,
            self.interro_4,
        ]
        return sum(n for n in total if n is not None)
    
    def __str__(self):
        return f"{self.eleve.nom} {self.eleve.postnom} {self.eleve.prenom} - {self.cours.nom}"
    
class Ajouter_les_notes_pour_examens(models.Model):
    eleve = models.ForeignKey(Tous_les_eleves,on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours,on_delete=models.CASCADE)
    semestre = models.ForeignKey(Semestre,on_delete=models.CASCADE)
    note_de_eleve = models.DecimalField(max_digits=5,decimal_places=1,null=True,blank=True)

    def __str__(self):
        return f"{self.eleve} {self.cours}"

class Permitions(models.Model):
    professeur = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    classe = models.ForeignKey(Classe,on_delete=models.CASCADE,null=True,blank=True)
    cours = models.ForeignKey(Cours,on_delete=models.CASCADE,null=True,blank=True)
    comptable = models.BooleanField(null=True,blank=True,unique=True)
    titulaire = models.BooleanField(null=True,blank=True)

    def __str__(self):
        return f"{self.professeur} {self.classe}"

class Detail_interros(models.Model):
    CHOISIR = [('interro1',"Interro numéro 1"),('interro2',"Interro numéro 2"),('interro3',"Interro numéro 3"),('interro4',"Interro numéro 4")]
    professeur = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    classe = models.ForeignKey(Classe,on_delete=models.CASCADE)
    cours = models.CharField(max_length=100)
    numero_interro = models.CharField(max_length=100,choices=CHOISIR)
    max_point = models.IntegerField()
    date = models.DateField()
    periode = models.ForeignKey(Periode,on_delete=models.CASCADE)

    def __str__(self):
       return f"{self.professeur} {self.classe} {self.cours} {self.get_numero_interro_display()}"

class Detail_examens(models.Model):
    CHOISIR = [('examen1ereSEMESTRE',"Examen 1ère Semestre"),('examen2emeSEMESTRE',"Examen 2éme Semestre")]
    professeur = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE) #ON RECUPERE LES UTILISATEURS QUI ONT DE COMPTE DANS LES SYSTEME
    classe = models.ForeignKey(Classe,on_delete=models.CASCADE)
    cours = models.CharField(max_length=100)
    examen = models.CharField(max_length=100,choices=CHOISIR)
    max_point = models.IntegerField()
    date = models.DateField()
    semestre = models.ForeignKey(Semestre,on_delete=models.CASCADE)

    def __str__(self):
       return f"{self.professeur} {self.classe} {self.cours} {self.get_examen_display()}"




