from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Patient(models.Model):
    nom = models.CharField(max_length=40, null=False)
    prenom = models.CharField(max_length=30, null=False)
    age = models.IntegerField(null=False)
    genre = models.CharField(null=False, choices=(('M','Masculin'),('F', 'Feminin'),('NR','non renseigné')), max_length=20)
    numtel = models.CharField(null=False)
    adresse = models.CharField(null=False)

    def __str__(self):
        return f"{self.prenom} {self.nom}"
    

class Medecin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nom = models.CharField(max_length=40, null=False)
    prenom = models.CharField(max_length=30, null=False)
    genre = models.CharField(null=False, choices=(('M','Masculin'),('F', 'Feminin'),('NR','non renseigné')), max_length=20)
    adresse_cabinet = models.CharField(null=False)
    type_medecin = models.CharField(null=False)
    les_patients = models.ManyToManyField(Patient, related_name="les_medecins")



class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="consultations")
    description = models.TextField(null=False)
    date = models.DateTimeField(null=False, auto_now_add=True)
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE, related_name="consultations")

    def get_patient_url(self):
        return reverse("patient", args=[self.patient.id])
    
    class Meta:
        ordering = ['-date']

class Medicament(models.Model):
    ETAT_CHOIX = [
        ("commercialise", "Commercialisé"),
        ("arrete", "Arrêt de commercialisation"),
    ]

    nom = models.CharField(max_length=100, unique=True)
    rcp = models.TextField()
    incompatibles = models.ManyToManyField("self",blank=True,symmetrical=True,related_name="incompatibilites")
    etat = models.CharField(max_length=30, choices=ETAT_CHOIX, default="commercialise")
    necessite_ordonnance = models.BooleanField(default=True)

    def __str__(self):
        return self.nom

class Traitement(models.Model):
    medicament = models.ForeignKey(Medicament,on_delete=models.PROTECT,related_name="traitements")
    quantite = models.IntegerField(null=False)
    contenant = models.CharField(null=False, max_length=20)
    duree_jour = models.IntegerField(null=False)
    nb_dose_par_jour = models.IntegerField(null=False)
    moment_journee = models.CharField(max_length=100, null=False)
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, related_name="traitements")




    
