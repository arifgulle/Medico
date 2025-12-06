from django import forms
from django.forms import ModelForm
from medico.models import *

class ConsultationForm ( ModelForm ) :
    class Meta :
        model = Consultation
        fields = ["patient", "description"] 
        labels = {
            "patient": "Patient",
            "description": "Description",
            
        }

class TraitementForm ( ModelForm ) :
    class Meta :
        model = Traitement
        fields = ["medicament", "quantite", "contenant", "duree_jour", "nb_dose_par_jour", "moment_journee"]
        labels = {
            "medicament": "nom du médicament",
            "quantite": "quantité prescrite",
            "contenant": "contenant",
            "duree_jour": "durée du traitement (en jours)",
            "nb_dose_par_jour": "nombre de doses par jour",
            "moment_journee": "heure de prise du medicament",
        } 

class PatientForm ( ModelForm ) :
    class Meta :
        model = Patient
        fields = ["nom", "prenom", "age", "genre", "numtel", "adresse"] 
        labels = {
            "nom": "Nom",
            "prenom": "Prénom",
            "age": "Âge",
            "genre": "Genre",
            "numtel": "Numéro de téléphone",
            "adresse": "Adresse",
            
        }

class MedicamentForm(ModelForm):
    class Meta:
        model = Medicament
        fields = ["nom", "rcp", "incompatibles", "etat", "necessite_ordonnance"]
        labels = {
            "nom": "Nom du médicament",
            "rcp": "Résumé des caractéristiques du produit (RCP)",
            "incompatibles": "Médicaments incompatibles (appuyer sur ctrl et cliquer pour selectionner plusieurs)",
            "etat": "État du médicament",
            "necessite_ordonnance": "Nécessite une ordonnance",
        }
        widgets = {
            "incompatibles": forms.SelectMultiple(attrs={"class": "form-select"}),
        }