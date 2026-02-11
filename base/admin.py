from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser,Classe,Tous_les_eleves,Periode,Frais_a_payer,Frais_scolaire,Cours,Detail_examens,Detail_interros,Ajouter_les_notes,Semestre,Annee_scolaire,Permitions,Ajouter_les_notes_pour_examens

# Register your models here.
admin.site.register(Annee_scolaire)
admin.site.register(Semestre)
admin.site.register(Periode)
admin.site.register(Classe)
admin.site.register(Cours)
admin.site.register(Tous_les_eleves)
admin.site.register(Ajouter_les_notes)
admin.site.register(Permitions)
admin.site.register(Ajouter_les_notes_pour_examens)
admin.site.register(Frais_scolaire)
admin.site.register(Frais_a_payer)
admin.site.register(Detail_interros)
admin.site.register(Detail_examens)

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username','prenom','numero','email','is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (
            'Informations Supplementaires',{'fields':('prenom','numero','address','profession','image_de_profil')}
        ),
    )

    

admin.site.register(CustomUser, CustomUserAdmin)



