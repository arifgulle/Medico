from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from medico.models import *

# Register your models here.
admin.site.register(Consultation)
admin.site.register(Medecin)
admin.site.register(Traitement)
admin.site.register(Patient)
admin.site.register(Medicament)

class MedecinInLine(admin.StackedInline):
    model = Medecin
    can_delete = False
    verbose_name_plural = 'medecin'
    fk_name= 'user'

class UserAdmin (BaseUserAdmin):
    inlines=(MedecinInLine, )

admin.site.unregister(User)
admin.site.register(User, UserAdmin)
