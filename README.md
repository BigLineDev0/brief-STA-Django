# STA - Système de Traçabilité d’Activité

STA est une application web développée avec Django permettant de centraliser et sécuriser le suivi des activités d’une équipe technique.

## Objectif du projet

Le projet répond à un problème de suivi manuel des activités via WhatsApp, Excel et emails, qui rendait :

- le suivi difficile,
- les données peu sécurisées,
- les rapports compliqués à produire.

STA permet donc de :

- centraliser les activités,
- sécuriser les accès,
- automatiser les logs,
- améliorer la traçabilité des actions.

---

# Technologies utilisées

- Python
- Django
- MySQL
- Bootstrap 5
- FontAwesome
- Git & GitHub

---

# Fonctionnalités principales

## Authentification

- Inscription
- Connexion
- Déconnexion

## Gestion des activités

- Ajouter une activité
- Modifier une activité
- Supprimer une activité
- Voir les détails d’une activité
- Upload d’images
- Résumer de l'activité avec l'IA

## Gestion des catégories

- Ajouter une catégorie
- Modifier une catégorie
- Supprimer une catégorie

## Dashboard

- Total des activités
- Total des catégories
- Total des utilisateurs
- Activités récentes

## Sécurité

- Seul l’auteur peut modifier/supprimer ses activités
- Utilisation des Mixins Django

## Automatisation

- Utilisation des Django Signals pour générer automatiquement des logs dans le terminal.

---

# Installation

## Cloner le projet

```bash
git clone https://github.com/BigLineDev0/brief-STA-Django

```
### Créer un environnement virtuel
- python -m venv .venv

- Linux: source .venv/bin/activate

- Windows : .venv\Scripts\activate

### Installer les dépendances

- pip install -r requirements.txt

### Configurer la base de données

- Configurer dans `settings.py`.

### Appliquer les migrations

- python manage.py makemigrations
- python manage.py migrate

### Lancer le serveur

python manage.py runserver

Accès :

http://127.0.0.1:8000

http://127.0.0.1:8000/admin


## Concepts Django utilisés
- Class-Based Views (CBV)
- ModelForm
- LoginRequiredMixin
- UserPassesTestMixin
- Pagination
- Django Signals
- Gestion des médias

## Bonnes pratiques appliquées
- Architecture modulaire
- Séparation frontend/backend
- Optimisation des requêtes SQL
- Réutilisation des templates avec base.html
- Sécurisation des accès
- Code maintenable et évolutif

## Auteur
Projet réaliser par :
- Aliou DIALLO
- Développeur Fullstack & Mobile

# Coach
- Cheikh Saliou TALLA