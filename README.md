# 🍽️ Alimentation & Gastronomie Sénégal — MongoDB

Application web d'analyse de données pour la restauration et livraison de plats sénégalais.

## 🛠️ Technologies utilisées

- MongoDB 6.0 (Docker)
- Python 3.14 + Flask
- PyMongo
- HTML5 / CSS3 / JavaScript
- Chart.js

## 📁 Structure du projet
alimentation_senegal/
├── app.py                  ← Backend Flask (10 routes API)
├── import_data.js          ← Script d'import MongoDB
├── rapport.html            ← Rapport du projet
├── README.md               ← Ce fichier
├── templates/
│   └── index.html          ← Frontend (interface + graphiques)
└── venv/                   ← Environnement virtuel Python
## 🚀 Installation et lancement

### 1. Prérequis

- Docker Desktop installé et en cours d'exécution
- Python 3.x installé
- MongoDB en cours d'exécution sur le port 27017

### 2. Lancer MongoDB via Docker

```bash
docker run -d --name mongo-db -p 27017:27017 mongo:6
```

### 3. Importer le dataset

Ouvrir MongoDB Compass ou mongosh et exécuter :

```bash
mongosh alimentation_senegal import_data.js
```

Ou copier-coller le contenu de `import_data.js` dans le shell Compass.

### 4. Installer les dépendances Python

```bash
cd alimentation_senegal
python -m venv venv
venv\Scripts\activate
pip install flask pymongo
```

### 5. Lancer l'application

```bash
python app.py
```

Ouvrir le navigateur sur : **http://127.0.0.1:5000**

## 📊 Fonctionnalités

| Question | Description |
|----------|-------------|
| Q1 | Restaurants de Dakar avec leurs plats (note décroissante) |
| Q2 | Dépenses totales par client (commandes livrées) |
| Q3 | Top 3 plats les plus commandés |
| Q4 | Revenus par mode de paiement + graphique |
| Q5 | Clients ayant commandé tofu ET poisson |
| Q6 | Dashboard $facet : statuts, revenus mensuels, top clients |
| Q7 | Restaurants les plus proches (géolocalisation) |
| Q8 | Performance des livreurs |
| Q9 | Commandes végétariennes/vegan |
| Q10 | Recommandations de plats personnalisées |

## 🗃️ Collections MongoDB

- **restaurants** : 4 documents
- **plats** : 5 documents
- **clients** : 4 documents
- **livreurs** : 3 documents
- **commandes** : 4 documents