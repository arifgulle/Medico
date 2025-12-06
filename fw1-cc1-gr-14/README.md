GAUTHIER Lucas 22301063 - L3 MIAGE
LAPARRA Thomas 22209731 - L3 MIAGE
LANDOIS - BASTIEN Martin - L3 Ingé
GULLE Arif 22305546 - L3 MIAGE


Pour accèder a l'admin : superuser = gulle ,mdp = bidule10! on utilise ce même mot de passe pour tous les user.


commandes git utilisées au cours du projet :

git config --global user.name "..."
git config --global user.email "...@etu.univ-orleans.fr"
git clone https://...@pdicost.univ-orleans.fr/git/scm/fw2025/fw1-cc1-gr14.git

git pull
git add .
git commit -m ""
git push
git tag
git push origin --tags


Question 1 - commandes utilisées :

cd Workspace

cd CC\_FrameWorkWeb

django-admin startproject cc

cd cc

python manage.py runserver 0.0.0.0:8000 \&

python manage.py startapp medico

Question 2 : pas de commandes

Question 3 : choix effectués :

patient_genre est un CharField ayant pour options masculin, feminin ou non renseigné

patient_age est un IntegerField et date est un DateTimeField rempli automatiquement en prévision de la question 7
commandes utilisées : 
python manage.py makemigrations
python manage.py migrate
python manage.py shell
from medico.models import Consultation
from django.utils import timezone
Consultation.objects.all()
c1 = Consultation(patient_nom="Dupont", patient_prenom="Jean", patient_genre="M", patient_age="50", description="Migraines", date=timezone.now()) 
c1.save()

Question 4 : 
commandes utilisée :
python manage.py loadata examples

Question 5 : pas de commandes

Question 6 : pas de commandes

Question 7 : pas de commandes 

Question 8 : pas de commandes 

Question 9 : pas de commandes

Question 10 : pas de commandes 

Question 11 :
- Medicament est un charfield afin de mettre le nom du médicament sous forme de chaîne de caractère
- Quanite est un IntegerField afin de mettre un type int
- Contenant est de type charfield
- Duree_de_jour est de type IntegerField
- Consultation est une ForeignKey afin de faire le lien entre le modèle consultation et Traitement car comme dit dans la question "Une consultation peut-être associée à un
nombre arbitraire de traitements. Un traitement n’est associé qu’à une seule consultation."

Attributs en plus choisis:

- nb_dose_par_jour est un IntegerField pour savoir combien de comprimé ou autres le patient doit consommer par jour
- moment_journee est un Charfield pour savoir a quelle moment de la journée le patient doit consommer le médicament (matin, midi, soir, après le repas...)

Question 12 :

commandes utilisées : 
python manage.py makemigrations    pour enregistrer le modèle Traitement
python manage.py migrate

ajout de TraitementForm au forms.py, création du template traitement_form pour l'ajout d'un nouveau traitement a une consultation et la modification d'un traitement déjà existant et du template supprimer_traitement pour demander une validation avant la suppression, création des vues nouveau_traitement, modifier_traitement et supprimer_traitement. Modification du template detailsConsultation pour qu'en plus des informations de la consultation, une liste des traitements associés y soit affichée, les options de modification, suppression et ajout d'un nouveau traitement sont accessibles via la page détaillée d'une consultation résultant de ce template.

Question 13 :

L'application medico a pour but de permettre a un médecin de gérer l'historique de ses consultations, lorsqu'un médecin termine une consultation avec un patient il en renseigne les informations dans l'application medico qui lui permet d'archiver les informations de ses consultations, patients, traitements etc. L'objectif de cette extension est d'augmenter la quantité d'information qu'un médecin peut enregistrer sur l'application, il aura ainsi plus de faciliter a retrouver les informations de ses patients, leurs traitements actifs, leurs dernières consultations etc. pour pouvoir prendre des décisions sur les médicaments a utiliser ou a éviter en fonction des traitements prescrits au patient par différents spécialistes ou pour transmettre le dossier médical du patient a d'autres professionnels de santé.

Mise en place :
- Création du modèle patient avec toutes les infos : nom, prénom, genre et âge

- Création d’une page avec la liste de tous les patients, accessible depuis la barre de navigation, proposant pour chaque patient les actions qui permettent de voir un patient de le modifier ou de le supprimer (quand on supprime un patient toutes ses anciennes consultations et ses traitements seront supprimés). Voir un patient redirige vers la page décrite ci-dessous.

- Création d’une page avec les infos du patient et la liste de ses anciennes consultations (avec le médecin connecté) par ordre chronologique (la plus récente en premier), chaque consultation dispose des actions voir, éditer et supprimer. L’action voir permet d’arriver sur la page détaillée de la consultation contenant la liste des traitements. De plus la page du patient dispose d'une liste des traitements actifs du patient. Un traitement est dit actif quand la date de la consultation associée au traitement a laquelle on ajoute la durée du traitement donne une date ultérieure à aujourd'hui. La liste des traitements actifs comporte tous les traitements actifs peut importe le médecin les ayant prescrits.

- Création d’un formulaire pour ajouter des nouveaux patients.

- Modification du formulaire consultation, on peut maintenant choisir un patient déjà créé ou cliquer sur un bouton nouveau patient qui nous redirige vers le formulaire de création d’un nouveau patient, le formulaire de création d’un patient est également accessible depuis la barre de navigation.

- Création d’une page d’accueil accessible depuis la barre de navigation, composée d’une image et d’un mode d’emploi du fonctionnement du site.

- Création d'un modèle médecin comportant les informations : nom, prénom, type (généraliste ou nom de la spécialité), genre, adresseCabinet. Chaque consultation est rattachée a un médecin, et chaque patient peut avoir un ou plusieurs médecins, un médecin a plusieurs patients.
Les informations d'un patient ne sont accessibles que par le ou les médecins auxquels il est rattaché afin de protéger la confidentialité des patients. La page liste des patients ne montre au médecin que ses patients de même pour les consultations. Un médecin ne peut donc voir/modifier/supprimer que ses propres patients et consultations. Il dispose également de la possibilité de transmettre un patient a un autre médecin.

- Un médecin est rattaché au modèle User, ainsi quand depuis l'administration Django un nouvel utilisateur est ajouté, Les informations du médecin sont demandées et le médecin est ensuite ajouté a la liste des médecins. Il peut donc s'identifier et avoir accès a ses patients, consultations etc.

- ajout d'un modèle médicament ayant pour but d'intégrer a l'application les incompatibilités entre médicaments, la nécessité ou non d'une ordonnance et l'état de commercialisation du médicament. Lors de l'ajout d'un médicament on peut sélectionner les médicaments non compatibles parmi ceux déjà présents dans la base de donnée. Les médicaments ajoutés par un médecin sont visibles et modifiables par tous les médecins. La fonctionnalité principale résultant de ce modèle est l'apparition d'un message d'erreur lorsqu'un médecin essaie de prescrire a un patient un traitement comportant un médicament incompatible avec un médicament présent parmi ses traitements actifs.

commandes utilisées : python manage.py makemigrations et python manage.py migrate a chaque modification du modèle.


