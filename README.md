# 🧹 Salesforce Civility Cleaner

Application Python interactive développée avec Streamlit permettant de standardiser automatiquement la colonne **Civilité** dans des fichiers exportés depuis un CRM (ex: Salesforce).

---

## 📌 Contexte

Dans les bases de données CRM, il est fréquent d’avoir :
- des valeurs de civilité manquantes
- des formats incohérents (M., Monsieur, Mr, etc.)
- des données non harmonisées selon la langue

Ce projet vise à **automatiser le nettoyage et la standardisation** de ces informations afin d'améliorer la qualité des données et faciliter les imports.

---

## 🎯 Objectifs

- Remplir automatiquement la civilité uniquement si elle est vide
- Standardiser les valeurs selon le **genre** et la **langue**
- Préserver les données existantes (aucune écrasement)
- Générer un fichier prêt à être importé dans Salesforce

---

## ⚙️ Fonctionnalités

- 📤 Import de fichier CSV
- 🔍 Détection et sélection des colonnes (ID, Genre, Langue, Civilité)
- 🌍 Normalisation automatique de la langue (FR / EN)
- 👤 Normalisation du genre (Male / Female)
- 🧠 Attribution intelligente de la civilité :
  - FR → M., Mme / Monsieur, Madame
  - EN → Mr, Ms
- 🛡️ Remplissage uniquement des champs vides
- 📊 Statistiques sur les données traitées
- ⬇️ Export d’un fichier propre et prêt pour mise à jour CRM

---

## 📊 Exemple avant / après

| Id | Genre | Langue | Civilité (avant) | Civilité (après) |
|----|------|--------|------------------|------------------|
| 001 | femme | fr | (vide) | Mme |
| 002 | male | en | (vide) | Mr |
| 003 |  | fr | Madame | Madame |

---

## 🛠️ Technologies utilisées

- Python
- Pandas
- Streamlit
- Numpy

---

## 🚀 Lancer l’application

```bash
pip install -r requirements.txt
streamlit run app.py
