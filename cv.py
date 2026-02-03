import streamlit as st

# ====== CONFIG PAGE ======
st.set_page_config(
    page_title="PORTFOLIO",
    page_icon="📄",
    layout="wide"
)

# ====== SIDEBAR ======
st.sidebar.title("📄Curriculum Vitae")
st.sidebar.markdown("---")

st.sidebar.markdown("""
### 👤 Informations personnelles

📧 **Email :** assanesambe05@gmail.com  
📞 **Téléphone :** +221 77 804 76 50

🌍 ** Date et Lieu de naissance :**Né le  05/09/2005 à DAKAR
""")



# ====== CONTENU PRINCIPAL ======
st.title("ASSANE SAMBE")
st.subheader("Développeur Python |Géomaticien")

# ====== À PROPOS ======
st.header("🧾 Profil")
st.write("""
 Je suis un développeur passionné par la topographie et la géographie, spécialisé dans la création de carte, efficaces et orientées données.
""")

# ====== COLONNES ======
col1, col2 = st.columns(2)

with col1:
    st.header("🎓 Formations")
    st.write("""
    - BTS
     
    - BAC
    """)

    st.header("💼 Expériences")
    st.write("""
    - Récolte de donnée de Massalikoul Djinal
    - Création de carte à partir  d'ARCGIS et de QGIS
    - Projets dessin de plan (RDC, Etage, Térasse, Masse)
    - Levée topographique à NDIAKHIRATE
    - Utilisation d'appareils topographiques comme le GPS et la station totale
    """)

with col2:
    st.header("🛠️ Compétences")

    st.write("Python")
    st.progress(60)

    st.write("SIG")
    st.progress(85)

    st.write("Cartographie")
    st.progress(70)


