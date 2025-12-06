from django.urls import path
from django.contrib.auth import views as auth_view

from . import views

urlpatterns = [
    path("about", views.about, name="about"),
    path("", views.home, name="home"),
    path("consultations/<int:consultation_id>",views.detailConsultation,name="consultation"),
    path("consultations/", views.listeConsultations, name="liste_consultations"),
    path("nouvelle_consultation/", views.new_consultation, name="new_consultation"),
    path("effacer_consultation/<int:consultation_id>", views.delete_consultation, name="effacer_consultation"),
    path("changer_consultation/<int:consultation_id>", views.changer_consultation,name="changer_consultation"),
    path('consultations/<int:consultation_id>/nouveau_traitement/', views.nouveau_traitement, name='nouveau_traitement'),
    path('traitement/<int:traitement_id>/modifier/', views.modifier_traitement, name='modifier_traitement'),
    path('traitement/<int:traitement_id>/supprimer/', views.supprimer_traitement, name='supprimer_traitement'),
    path("listeMedecin/", views.liste_medecin, name="liste_medecin"),
    path("login/", auth_view.LoginView.as_view(template_name="medico/login.html"), name='login'),
    path("logout/", auth_view.LogoutView.as_view(), name= "logout"),
    path("ajouter_patient/", views.ajouter_patient, name="ajouter_patient"),
    path("listePatient/", views.liste_patient, name="liste_patient"),
    path("patient/<int:patient_id>", views.detail_patient, name="patient"),
    path("patient/<int:patient_id>/modifier/", views.modifier_patient, name="modifier_patient"),
    path("patient/<int:patient_id>/supprimer/", views.supprimer_patient, name="supprimer_patient"),
    path("patient/<int:patient_id>/transmettre/", views.transmettre_patient, name="transmettre_patient"),
    path("medicaments/", views.liste_medicaments, name="liste_medicaments"),
    path("medicaments/ajouter/", views.ajouter_medicament, name="ajouter_medicament"),
    path("medicament/<int:medicament_id>/", views.detail_medicament, name="detail_medicament"),
    path("medicament/modifier/<int:medicament_id>/", views.modifier_medicament, name="modifier_medicament"),
    path("medicament/supprimer/<int:medicament_id>/", views.supprimer_medicament, name="supprimer_medicament"),
    path("mode_emploi/", views.mode_emploi, name="mode_emploi"),
]