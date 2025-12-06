from django.utils import timezone
from datetime import timedelta
import http
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from medico.forms import *
from medico.models import *
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden 
from django.contrib import messages

# Create your views here.
def about(request):
    return render(request,"medico/about.html")

def home(request):
    return render(request,"medico/home.html")

@login_required
def mode_emploi(request):
    return render(request, "medico/mode_emploi.html")

@login_required
def detailConsultation(request, consultation_id):
    consultation = get_object_or_404(Consultation, pk=consultation_id)
    medecin = Medecin.objects.get(user=request.user)
    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à voir cette consultation.")
    traitements = consultation.traitements.all()
    return render(request, "medico/detailConsultation.html", {
        "consultation": consultation,
        "traitements": traitements,
    })

@login_required
def listeConsultations(request):
    medecin = Medecin.objects.get(user=request.user)
    consultations = Consultation.objects.filter(medecin=medecin)
    return render(request, "medico/listeConsultations.html", {"consultations": consultations})

def check_save(form,user):
    if form.is_valid():
        consultation = form.save(commit=False)
        consultation.medecin = user
        consultation.save()
        return consultation.id

@login_required
def new_consultation(request):
    medecin = Medecin.objects.get(user=request.user)
    if request.method == "POST":
        form = ConsultationForm(request.POST)
        form.fields["patient"].queryset = medecin.les_patients.all()
        id = check_save (form,medecin)
        return redirect("consultation", consultation_id=id)
    else:
        form = ConsultationForm()
        form.fields["patient"].queryset = medecin.les_patients.all()
        return render(request, "medico/consultation_form.html", {"form": form,"button_label": "Nouvelle Consultation","ajouter_patient_url": reverse("ajouter_patient")})
    
@login_required   
def delete_consultation(request, consultation_id):
    consultation = get_object_or_404(Consultation, pk=consultation_id)
    medecin = Medecin.objects.get(user=request.user)
    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à supprimer cette consultation.")
    next_url = request.GET.get('next', None)
    if request.method == "POST":
        consultation.delete()
        return redirect(next_url or "liste_consultations")
    return render (request, "medico/delete_consultation.html", {"consultation": consultation, "return_url": next_url or None})

@login_required
def changer_consultation(request, consultation_id):
    consultation =get_object_or_404(Consultation, pk=consultation_id)
    medecin = Medecin.objects.get(user=request.user)
    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à changer cette consultation.")
    if request.method == "POST":
        form = ConsultationForm(request.POST,instance=consultation)
        form.fields["patient"].queryset = medecin.les_patients.all()
        id = check_save(form,medecin)
        return redirect("consultation", consultation_id=id)
    else:
        form = ConsultationForm(instance=consultation)
        form.fields["patient"].queryset = medecin.les_patients.all()
        return render(request,"medico/consultation_form.html",{"form": form, "button_label": "Modifier", "ajouter_patient_url": reverse("ajouter_patient")})

@login_required
def nouveau_traitement(request, consultation_id):
    consultation = get_object_or_404(Consultation, pk=consultation_id)
    medecin = Medecin.objects.get(user=request.user)

    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à créer un traitement.")

    if request.method == 'POST':
        form = TraitementForm(request.POST)
        if form.is_valid():
            traitement = form.save(commit=False)
            traitement.consultation = consultation
            patient = consultation.patient
            today = timezone.now().date()
            traitements_actifs = []
            for c in Consultation.objects.filter(patient=patient):
                for t in c.traitements.all():
                    fin_traitement = (c.date.date() if hasattr(c.date, 'date') else c.date) + timedelta(days=t.duree_jour)
                    if fin_traitement >= today:
                        traitements_actifs.append(t)
            medicament_choisi = traitement.medicament

            for t_actif in traitements_actifs:
                if t_actif.medicament in medicament_choisi.incompatibles.all() or medicament_choisi in t_actif.medicament.incompatibles.all():
                    messages.error(request, f"Le médicament '{medicament_choisi.nom}' est incompatible avec le traitement actif '{t_actif.medicament.nom}'.")
                    return render(request, 'medico/traitement_form.html', {'form': form,'consultation': consultation,'button_label': "Ajouter le traitement",'cancel_url': 'consultation'})
            traitement.save()
            messages.success(request, f"Le traitement '{medicament_choisi.nom}' a été ajouté avec succès.")
            return redirect('consultation', consultation_id=consultation.id)

    else:
        form = TraitementForm()

    return render(request, 'medico/traitement_form.html', {'form': form,'consultation': consultation,'button_label': "Ajouter le traitement",'cancel_url': 'consultation'})

def modifier_traitement(request, traitement_id ):
    traitement = get_object_or_404(Traitement, pk=traitement_id)
    consultation = get_object_or_404(Consultation, pk=traitement.consultation.id)
    medecin = Medecin.objects.get(user=request.user)
    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à modifier un traitement.")
    if request.method == 'POST':
        form = TraitementForm(request.POST, instance=traitement)
        if form.is_valid():
            traitement = form.save(commit=False)
            traitement.consultation = traitement.consultation 
            traitement.save()
            return redirect('consultation', consultation_id=traitement.consultation.id)
    else:
        form = TraitementForm(instance=traitement)

    return render(request, "medico/traitement_form.html", {"form": form,"consultation": traitement.consultation,"button_label": "Modifier le traitement","cancel_url": "consultation",})



def supprimer_traitement(request, traitement_id):
    traitement = get_object_or_404(Traitement, pk=traitement_id)
    consultation = get_object_or_404(Consultation, pk=traitement.consultation.id)
    medecin = Medecin.objects.get(user=request.user)
    if consultation.medecin != medecin:
        return HttpResponseForbidden("Vous n'êtes pas autorisé à supprimer un traitement.")
    if request.method == 'POST':
        consultation_id = traitement.consultation.id
        traitement.delete()
        return redirect('consultation', consultation_id=consultation_id)

    return render(request, "medico/supprimer_traitement.html", {
        "traitement": traitement,
    })

def liste_medecin(request):
    medecin = Medecin.objects.all()
    return render(request, "medico/listeMedecin.html", {"medecin": medecin})

@login_required
def ajouter_patient(request):
    medecin = Medecin.objects.get(user=request.user)
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            medecin.les_patients.add(form.instance)
            return redirect("liste_patient")
    else:
        form = PatientForm()
    return render(request, "medico/patient_form.html", {"form": form, "button_label": "Ajouter Patient"})

@login_required
def liste_patient(request):

    medecin = Medecin.objects.get(user=request.user)
    patient = medecin.les_patients.all()
    return render(request, "medico/listePatient.html", {"patient": patient})



@login_required
def detail_patient(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    medecin = Medecin.objects.get(user=request.user)
    if medecin not in patient.les_medecins.all():
        return HttpResponseForbidden("Vous n'êtes pas autorisé à voir ce patient.")
    
    consultations = Consultation.objects.filter(patient=patient, medecin=medecin)
    today = timezone.now().date()
    traitements_actifs = []
    toutes_consultations = Consultation.objects.filter(patient=patient)
    for consultation in toutes_consultations:
        for traitement in consultation.traitements.all(): 
            fin_traitement = (consultation.date.date() if hasattr(consultation.date, 'date') else consultation.date) + timedelta(days=traitement.duree_jour)
            if fin_traitement >= today:
                traitements_actifs.append({"traitement": traitement,"consultation": consultation,"fin_traitement": fin_traitement})
    return render(request, "medico/detailPatient.html", {"patient": patient,"consultations": consultations,"traitements_actifs": traitements_actifs,})


@login_required
def modifier_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    medecin = Medecin.objects.get(user=request.user)
    if medecin not in patient.les_medecins.all():
        return HttpResponseForbidden("Vous n'êtes pas autorisé à modifier ce patient.")
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("liste_patient")
    else:
        form = PatientForm(instance=patient)
    return render(request, "medico/patient_form.html", {"form": form, "button_label": "Modifier Patient"})

@login_required
def supprimer_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    medecin = Medecin.objects.get(user=request.user)
    if medecin not in patient.les_medecins.all():
        return HttpResponseForbidden("Vous n'êtes pas autorisé à supprimer ce patient.")
    if request.method == "POST":
        patient.delete()
        return redirect("liste_patient")
    return render(request, "medico/supprimer_patient.html", {"patient": patient})


@login_required
def transmettre_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    medecin_actuel = Medecin.objects.get(user=request.user)
    if medecin_actuel not in patient.les_medecins.all():
        return HttpResponseForbidden("Vous n'êtes pas autorisé à transmettre ce patient.")
    autres_medecins = Medecin.objects.exclude(id=medecin_actuel.id)
    if request.method == "POST":
        medecin_id = request.POST.get("medecin")
        medecin_cible = get_object_or_404(Medecin, id=medecin_id)
        medecin_cible.les_patients.add(patient)
        
        return redirect("patient", patient_id=patient.id)
    
    return render(request, "medico/transmettre_patient.html", {"patient": patient,"autres_medecins": autres_medecins})

@login_required
def ajouter_medicament(request):
    if request.method == "POST":
        form = MedicamentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_medicaments")
    else:
        form = MedicamentForm()

    return render(request, "medico/ajouter_medicament.html", {"form": form})

@login_required
def liste_medicaments(request):
    medicaments = Medicament.objects.all().order_by("nom")
    return render(request, "medico/liste_medicaments.html", {"medicaments": medicaments})

@login_required
def detail_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, pk=medicament_id)
    incompatibles = medicament.incompatibles.all()  

    return render(request, "medico/detailMedicament.html", {"medicament": medicament,"incompatibles": incompatibles,})

@login_required
def supprimer_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)

    if request.method == "POST":
        medicament.delete()
        return redirect("liste_medicaments")

    return render(request, "medico/supprimer_medicament.html", {"medicament": medicament})

@login_required
def modifier_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)

    if request.method == "POST":
        form = MedicamentForm(request.POST, instance=medicament)
        if form.is_valid():
            form.save()
            return redirect("liste_medicaments")
    else:
        form = MedicamentForm(instance=medicament)

    return render(request, "medico/ajouter_medicament.html", {"form": form})



