# Application de Gestion Financière pour Église Adventiste

## 📋 Description

Cette application web permet de gérer les finances d'une église Adventiste du Septième Jour, avec un suivi complet des dîmes, offrandes, offrandes locales et autres dépenses.

## ✨ Fonctionnalités

- **Tableau de bord** : Vue d'ensemble des finances avec totaux et dernières transactions
- **Gestion des transactions** : Ajout d'entrées (dîmes, offrandes) et de sorties (dépenses)
- **Rapports financiers** : Génération de rapports par catégorie
  - Rapport des dîmes
  - Rapport des offrandes
  - Rapport des offrandes locales
  - Rapport des dépenses
  - Rapport général
- **Export PDF** : Téléchargement des rapports au format PDF
- **Interface d'administration** : Gestion complète via l'admin Django

## 🚀 Installation

### Prérequis
- Python 3.8+
- pip

### Étapes d'installation

1. **Cloner le projet** (ou copier les fichiers)

2. **Installer les dépendances**
   ```bash
   pip install django weasyprint
   ```

3. **Configurer la base de données**
   ```bash
   python manage.py migrate
   ```

4. **Créer un superutilisateur** (optionnel, pour accéder à l'admin)
   ```bash
   python manage.py createsuperuser
   ```

5. **Lancer le serveur**
   ```bash
   python manage.py runserver
   ```

6. **Accéder à l'application**
   - Interface principale : http://localhost:8000/
   - Interface d'administration : http://localhost:8000/admin/

## 📁 Structure du projet

```
church_management/
├── church_management/      # Configuration du projet
│   ├── settings.py         # Paramètres Django
│   ├── urls.py             # URLs principales
│   └── ...
├── finances/               # Application de gestion financière
│   ├── models.py           # Modèles de données
│   ├── views.py            # Vues et logique métier
│   ├── admin.py            # Interface d'administration
│   ├── urls.py             # URLs de l'application
│   └── templates/finances/ # Templates HTML
│       ├── dashboard.html
│       ├── report.html
│       ├── report_pdf.html
│       └── add_transaction.html
└── manage.py
```

## 💡 Utilisation

### Catégories prédéfinies

L'application inclut les catégories suivantes :
- **Dîme** : 10% des revenus donnés à Dieu
- **Offrande** : Offrandes générales du culte
- **Offrande Locale** : Pour les besoins locaux de l'église
- **Offrande Missionnaire** : Pour les missions adventistes
- **Offrande École du Sabbat** : Pour l'école du sabbat
- **Sortie Matériel** : Achats de matériel liturgique
- **Sortie Utilities** : Électricité, eau, internet
- **Sortie Maintenance** : Entretien et réparation du bâtiment
- **Sortie Activités** : Activités sociales et spirituelles

### Ajouter une transaction

1. Cliquez sur "➕ Ajouter Transaction" depuis le tableau de bord
2. Remplissez le formulaire :
   - Type de transaction (Entrée/Sortie)
   - Catégorie
   - Montant
   - Date
   - Nom du donateur (optionnel)
   - Description (optionnel)
3. Enregistrez

### Générer un rapport

1. Depuis le tableau de bord, cliquez sur le type de rapport souhaité
2. Consultez les données affichées
3. Cliquez sur "📄 Télécharger PDF" pour exporter en PDF

## 🔐 Administration

L'interface d'administration Django permet de :
- Gérer les catégories
- Modifier/supprimer les transactions
- Consulter l'historique des rapports
- Gérer les utilisateurs

Accès : http://localhost:8000/admin/

## 🛠️ Technologies utilisées

- **Backend** : Python, Django
- **Base de données** : SQLite (par défaut)
- **Génération PDF** : WeasyPrint
- **Frontend** : HTML5, CSS3

## 📝 Notes

- Les dates sont au format YYYY-MM-DD
- Les montants sont en euros (€)
- L'application est responsive et fonctionne sur mobile

## 👨‍💻 Développeur

Application conçue pour la gestion financière des églises Adventistes du Septième Jour.

## 📄 Licence

Ce projet est fourni tel quel pour usage interne des églises.
