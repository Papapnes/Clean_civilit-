import streamlit as st
import pandas as pd
import numpy as np
from io import BytesIO

st.set_page_config(page_title="SF Civilité Cleaner", layout="wide")

st.title("🧹 Salesforce Civilité Cleaner")
st.caption("Remplir la colonne Civilité uniquement si vide, basé sur Genre + Langue.")

# =========================
# Helpers
# =========================
def read_csv_flexible(uploaded_file) -> pd.DataFrame:
    try:
        return pd.read_csv(uploaded_file)
    except Exception:
        return pd.read_csv(uploaded_file, sep=";")

def normalize_lang(x) -> str:
    if pd.isna(x):
        return "FR"
    s = str(x).strip().lower()

    if s in ["fr", "français", "francais", "french", "fra"]:
        return "FR"
    if s in ["en", "anglais", "english", "eng"]:
        return "EN"
    return "FR"

def normalize_gender(x) -> str:
    if pd.isna(x):
        return ""
    s = str(x).strip().lower()

    if s in ["female", "femme", "féminin", "feminin", "f"]:
        return "Female"
    if s in ["male", "homme", "masculin", "m", "h"]:
        return "Male"
    return ""

def civility_from_gender_lang(gender: str, lang: str, fr_style: str) -> str:
    # fr_style: "Abrégé" => M./Mme, "Complet" => Monsieur/Madame
    if lang == "FR":
        if gender == "Female":
            return "Mme" if fr_style == "Abrégé" else "Madame"
        return "M." if fr_style == "Abrégé" else "Monsieur"
    # EN
    return "Ms" if gender == "Female" else "Mr"


# =========================
# Upload
# =========================
uploaded_file = st.file_uploader("📤 Upload ton fichier CSV Salesforce", type=["csv"])
if uploaded_file is None:
    st.info("Ajoute un fichier CSV pour commencer.")
    st.stop()

df = read_csv_flexible(uploaded_file)

st.subheader("1) Aperçu du fichier")
st.dataframe(df.head(20), use_container_width=True)

# =========================
# Column selection
# =========================
st.subheader("2) Sélection des colonnes")

cols = df.columns.tolist()

col_id = st.selectbox("Colonne ID (recommandé pour import Salesforce)", cols)
col_genre = st.selectbox("Colonne Genre", cols)
col_langue = st.selectbox("Colonne Langue", cols)
col_civilite = st.selectbox("Colonne Civilité (à remplir si vide)", cols)

fr_style = st.radio("Format Civilité FR", ["Abrégé", "Complet"], index=0, horizontal=True)

default_lang = st.radio("Langue par défaut si vide", ["FR", "EN"], index=0, horizontal=True)
default_gender = st.radio("Genre par défaut si vide/inconnu", ["Male", "Female"], index=0, horizontal=True)

st.caption("✅ Option A activée : on remplit Civilité seulement si elle est vide.")

# =========================
# Run pipeline
# =========================
if st.button("🚀 Générer Civilité", type="primary"):

    temp = df.copy()

    # Normalisation
    temp["_lang_norm"] = temp[col_langue].apply(lambda x: normalize_lang(x) if not pd.isna(x) else default_lang)
    temp["_gender_norm"] = temp[col_genre].apply(normalize_gender)
    temp["_gender_norm"] = temp["_gender_norm"].where(temp["_gender_norm"] != "", default_gender)

    # Calcul civilité
    temp["_civilite_calc"] = temp.apply(
        lambda r: civility_from_gender_lang(r["_gender_norm"], r["_lang_norm"], fr_style),
        axis=1
    )

    # Remplir Civilité seulement si vide
    is_empty_civ = temp[col_civilite].isna() | (temp[col_civilite].astype(str).str.strip() == "")
    temp.loc[is_empty_civ, col_civilite] = temp.loc[is_empty_civ, "_civilite_calc"]

    # Résultat final (Salesforce-friendly)
    df_final = temp[[col_id, col_civilite]].copy()
    df_final.rename(columns={col_id: "Id constituant", col_civilite: "Civilité"}, inplace=True)

    # Drop rows without ID
    df_final = df_final[df_final["Id constituant"].notna()].copy()

    st.success("✅ Civilité générée (sans écraser les valeurs existantes).")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Lignes exportées", f"{len(df_final):,}".replace(",", " "))
    with c2:
        st.metric("Civilité remplie", int(is_empty_civ.sum()))
    with c3:
        st.metric("Civilité déjà existante", int((~is_empty_civ).sum()))

    st.subheader("3) Aperçu du résultat (Id constituant + Civilité)")
    st.dataframe(df_final.head(50), use_container_width=True)

    # Download CSV
    out = BytesIO()
    df_final.to_csv(out, index=False, encoding="utf-8-sig")

    st.download_button(
        "⬇️ Télécharger SF_update_civilite.csv",
        data=out.getvalue(),
        file_name="SF_update_civilite.csv",
        mime="text/csv"
    )
