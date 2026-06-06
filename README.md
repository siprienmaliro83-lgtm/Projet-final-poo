# Systeme de gestion des notes d'eleves

Application web Flask realisee dans le cadre d'un mini-projet de POO.

## Presentation

Ce projet permet de :

- enregistrer des eleves,
- ajouter et modifier des notes,
- calculer automatiquement les moyennes,
- afficher les resultats,
- generer un classement general,
- gerer les erreurs de saisie avec une exception personnalisee.

## Technologies

- Python 3
- Flask
- SQLite
- SQLAlchemy
- HTML5 / CSS3
- Bootstrap 5

## Concepts POO illustres

- Encapsulation : validation des notes et acces aux donnees via des methodes.
- Heritage : `Eleve` herite de `Personne`.
- Polymorphisme : `afficher_infos()` est redefinie dans `Eleve`.
- Composition : un eleve possede plusieurs notes via la relation SQLAlchemy.
- Exceptions personnalisees : `NoteInvalideException`.

## Installation

### 1. Creation de l'environnement virtuel

```bash
python -m venv venv
```

### 2. Activation

Sous Windows :

```bash
venv\Scripts\activate
```

### 3. Installation des dependances

```bash
pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

Puis ouvrir :

```text
http://127.0.0.1:5000
```

## Structure

```text
gestion_notes/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── models/
├── routes/
├── services/
├── templates/
├── static/
└── database/
```

## Captures d'ecran

Ajouter ici les captures du dashboard, de la liste des eleves, de l'ajout de note
et du classement.

## Notes techniques

- La base SQLite est creee automatiquement au premier lancement.
- Les tables sont generees via SQLAlchemy.
- Les messages Flash informent l'utilisateur en cas de succes ou d'erreur.

