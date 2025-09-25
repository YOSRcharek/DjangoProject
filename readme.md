# 🎉 Django Events Management Platform  

## 📌 Description  
Ce projet est une application web développée avec **Django** permettant de gérer des événements, des participants et des organisateurs.  
Il inclut :  
- Gestion des **événements** (création, mise à jour, suppression, listing).  
- Gestion des **personnes** (participants, organisateurs).  
- Système de **participation** reliant utilisateurs et événements.  
- Interface d’administration via **Django Admin**.  

---

## ⚙️ Fonctionnalités principales  
- 🔑 Authentification via Django (superuser et utilisateurs).  
- 🗓️ Création et gestion des événements avec titre, description, image, catégorie et dates.  
- 👥 Gestion des participants et organisateurs.  
- 📊 Suivi des participations (un utilisateur peut participer à plusieurs événements).  
- 📂 Interface admin sécurisée pour gérer toutes les données.  

---

## 🛠️ Technologies utilisées  
- **Backend** : Django 4.2 (Python 3.13)  
- **Base de données** : SQLite (par défaut, facilement remplaçable par PostgreSQL/MySQL)  
- **Frontend** : Templates Django (HTML, CSS, Bootstrap)  
- **Autres dépendances** :  
  - [Pillow](https://pypi.org/project/Pillow/) → gestion des images.  

---

## 📂 Structure du projet  

DjangoProject/
│── DjangoProject/ # Configuration principale du projet
│ ├── settings.py # Paramètres Django
│ ├── urls.py # Routes principales
│ ├── wsgi.py # Déploiement
│
│── App/ # Application principale (events, participation)
│ ├── models.py # Modèles : Event, Participation
│ ├── views.py # Logique métier
│ ├── urls.py # Routes spécifiques
│ ├── templates/ # Dossier des templates HTML
│
│── Person/ # Application pour la gestion des personnes
│ ├── models.py # Modèle Person
│ ├── views.py
│ ├── urls.py
│
│── manage.py # Commandes Django
│── requirements.txt # Dépendances Python
│── README.md # Documentation


---

## 🚀 Installation & exécution  

### 1️⃣ Cloner le projet  
```bash
git clone https://github.com/username/django-events.git
cd django-events
 ```

### 2️⃣ Créer un environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Linux/Mac
```
### 3️⃣ Installer les dépendances
```bash 
pip install -r requirements.txt
 ```
### 4️⃣ Effectuer les migrations
```bash
python manage.py makemigrations
python manage.py migrate
 ```
### 5️⃣ Créer un superuser (accès admin)
```bash 
python manage.py createsuperuser
 ```
### 6️⃣ Lancer le serveur
```bash 
python manage.py runserver
 ```

Accéder à : 👉 http://127.0.0.1:8000/

### 👨‍💻 Modèles principaux
Event

id

title

description

image

category

state

nb_participant

evt_date

creation_date

update_date

Person

cin

email

Participation

participation_date

Relation vers Event et User