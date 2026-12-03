# API Django : catalogue de produits

Exercice du cours OpenClassrooms sur Django REST Framework. Le projet expose un catalogue de catégories, de produits et d’articles. La branche de travail s’appelle `execrices-django`.

## Technologies

Python, Django 3.2, Django REST Framework, SQLite et Simple JWT. Les versions exactes sont dans [requirements.txt](requirements.txt).

## Installation locale

Ce dépôt utilise des dépendances anciennes et une configuration de développement. Ne pas le déployer tel quel. La procédure a été vérifiée avec Python 3.12. Le verrouillage de Setuptools conserve la compatibilité avec Simple JWT 4.7.2.

Depuis la racine du dépôt, sous PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Sous macOS ou Linux, activer le venv avec `source .venv/bin/activate`.

Pour remplir une **base de développement vide**, la commande `python manage.py init_local_dev` ajoute un catalogue et crée un compte administrateur de démonstration. Ne pas l’exécuter sur une base à conserver : elle supprime le catalogue existant avant de le recréer.

## Routes principales

| Route | Rôle |
|---|---|
| `/api/category/` | Consulter les catégories actives |
| `/api/product/?category_id=<id>` | Consulter les produits actifs, avec filtrage facultatif |
| `/api/article/?product_id=<id>` | Consulter les articles actifs, avec filtrage facultatif |
| `/api/admin/category/` et `/api/admin/article/` | Gérer le catalogue avec un compte authentifié marqué staff |
| `/api/token/` et `/api/token/refresh/` | Obtenir et renouveler un jeton JWT |

## Vérifications

```bash
python manage.py check
python manage.py test
```

Django utilise une base SQLite de test séparée. Les tests de [shop/tests.py](shop/tests.py) couvrent les permissions des routes d’administration, la liste publique des articles actifs et isolent les appels à Open Food Facts.
