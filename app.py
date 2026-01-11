import streamlit as st
import joblib
import pandas as pd

# Chargement du modèle
try:
    model = joblib.load('final_scoring_model.pkl')
except:
    st.error("⚠️ Fichier 'final_scoring_model.pkl' introuvable dans le dossier.")

st.set_page_config(page_title="Scoring Crédit Bancaire", layout="centered")

st.title("🏦 Système de Décision de Crédit")
st.markdown("---")

st.subheader("📝 Informations du Client")
st.write("Veuillez saisir les caractéristiques du dossier pour obtenir une évaluation du risque.")

# --- SECTION NUMÉRIQUE AVEC BORNES ET INFOS ---
col1, col2 = st.columns(2)

with col1:
    # Variable A1 (ex: Âge ou durée)
    a1 = st.number_input("Variable A1", min_value=13.0, max_value=90.0, value=30.0, step=0.1,
                         help="Entrez une valeur entre 13.0 et 90.0")
    st.caption("📌 Plage autorisée : **13.0 à 90.0**")

    # Variable A2 (ex: Ratio d'endettement)
    a2 = st.number_input("Variable A2", min_value=0.0, max_value=30.0, value=10.0, step=0.1,
                         help="Entrez une valeur entre 0.0 et 30.0")
    st.caption("📌 Plage autorisée : **0.0 à 30.0**")

with col2:
    # Variable A3 (ex: Ancienneté ou score interne)
    a3 = st.number_input("Variable A3", min_value=0.0, max_value=1000.0, value=5.0, step=1.0,
                         help="Entrez une valeur entre 0 et 1000")
    st.caption("📌 Plage autorisée : **0 à 1000**")

    # Variable A4 (ex: Revenu ou épargne)
    a4 = st.number_input("Variable A4", min_value=0.0, max_value=100000.0, value=100.0, step=10.0,
                         help="Entrez une valeur entre 0 et 100 000")
    st.caption("📌 Plage autorisée : **0 à 100 000**")

st.markdown("---")
st.subheader("📁 Variables Catégorielles")

c1, c2, c3 = st.columns(3)
with c1:
    a5 = st.selectbox("Catégorie A5", ['g', 'p'])
with c2:
    a6 = st.selectbox("Catégorie A6", ['c', 'q', 'w', 'i', 'aa', 'ff', 'k', 'cc', 'm', 'x', 'd', 'e', 'j', 'r'])
with c3:
    a7 = st.selectbox("Catégorie A7", ['v', 'h', 'bb', 'ff', 'j', 'z', 'o', 'dd', 'n'])

# --- BOUTON D'ANALYSE ---
st.markdown("###")
if st.button("ANALYSER LE DOSSIER", use_container_width=True):
    # Création du DataFrame
    data = pd.DataFrame([[a1, a2, a3, a4, a5, a6, a7]], 
                        columns=['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7'])
    
    # Conversion impérative en 'category' pour XGBoost
    for col in ['A5', 'A6', 'A7']:
        data[col] = data[col].astype('category')
        
    # Prédiction
    proba = model.predict_proba(data)[:, 1][0]
    
    # Verdict basé sur votre SEUIL MAGIQUE : 0.499
    if proba >= 0.499:
        st.error(f"### ❌ DÉCISION : CRÉDIT REFUSÉ")
        st.write(f"**Niveau de risque détecté :** {proba:.2%}")
        st.progress(proba)
    else:
        st.success(f"### ✅ DÉCISION : CRÉDIT ACCORDÉ")
        st.write(f"**Niveau de risque détecté :** {proba:.2%}")
        st.progress(proba)
    
    # Indicateur de confiance
    certitude = abs(proba - 0.5) * 2
    st.info(f"Indice de confiance du modèle : {certitude:.1%}")