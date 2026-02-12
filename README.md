# 🧹 Salesforce Civilité Cleaner (Streamlit)

Application Streamlit pour **remplir la colonne Civilité uniquement si elle est vide** (Option A),
en se basant sur **Genre + Langue** dans un export CSV Salesforce.

---

## 🎯 Objectif

- Importer un fichier CSV exporté depuis Salesforce
- Utiliser les colonnes **Genre** et **Langue** pour calculer la **Civilité**
- **Remplir seulement les lignes où Civilité est vide** (ne jamais écraser l’existant)
- Générer un fichier final prêt à importer dans Salesforce :
  - `Id constituant`
  - `Civilité`

---

## ⚙️ Logique du Pipeline

### 1) Upload CSV
L’utilisateur charge un export Salesforce en CSV.  
L’app supporte `,` et `;` comme séparateur.

### 2) Sélection des colonnes
L’utilisateur sélectionne :
- ID (ex : `Id constituant`)
- `Genre`
- `Langue`
- `Civilité`

### 3) Normalisation (robuste)
#### Langue → `FR` ou `EN`
Exemples reconnus :
- FR : `fr`, `français`, `francais`, `french`
- EN : `en`, `anglais`, `english`

#### Genre → `Male` ou `Female`
Exemples reconnus :
- Female : `female`, `femme`, `féminin`, `feminin`, `f`
- Male : `male`, `homme`, `masculin`, `m`, `h`

### 4) Calcul de la Civilité (Genre + Langue)
Règles :

| Langue | Genre | Civilité |
|--------|------|----------|
| FR | Female | Mme / Madame |
| FR | Male | M. / Monsieur |
| EN | Female | Ms |
| EN | Male | Mr |

Le format FR peut être :
- Abrégé : `M.` / `Mme`
- Complet : `Monsieur` / `Madame`

### 5) Option A (sécurité)
✅ **Civilité est remplie seulement si vide**
- vide = `NaN` ou string vide `" "`  
❌ Si une Civilité existe déjà → elle reste inchangée.

### 6) Export
L’app produit :
- `SF_update_civilite.csv` (UTF-8-SIG)
- Colonnes exportées :
  - `Id constituant`
  - `Civilité`

---

## 📦 Dépendances

- streamlit
- pandas
- numpy

---

## ▶️ Lancer localement

```bash
pip install -r requirements.txt
streamlit run app.py