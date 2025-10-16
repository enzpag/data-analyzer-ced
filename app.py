import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- CONFIGURAZIONE DELLA PAGINA ---
st.set_page_config(page_title="Data Analyzer", layout="wide")

# --- TITOLO E DESCRIZIONE ---
st.title("📊 Data Analyzer")
st.write("""
Questa applicazione analizza file CSV contenenti dati numerici (es. accessi, errori, tempi medi).
Genera statistiche descrittive, grafici e una matrice di correlazione per individuare relazioni tra variabili.
""")

# --- UPLOAD DEL FILE CSV ---
file = st.file_uploader("Carica un file CSV", type=["csv"])

if file:
    # Lettura del dataset
    df = pd.read_csv(file)

    # --- ANTEPRIMA ---
    st.subheader("📋 Anteprima dei dati caricati")
    st.dataframe(df.head())

    # --- INFORMAZIONI GENERALI ---
    st.markdown("### 🧾 Informazioni generali sul dataset")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Numero di righe:**", df.shape[0])
        st.write("**Numero di colonne:**", df.shape[1])
        st.write("**Colonne numeriche:**", list(df.select_dtypes(include='number').columns))
    with col2:
        st.write("**Valori nulli per colonna:**")
        st.write(df.isnull().sum())

    # --- STATISTICHE DESCRITTIVE ---
    st.markdown("### 📈 Statistiche descrittive")
    st.dataframe(df.describe().T.style.format("{:.2f}"))

    # --- GRAFICO LINEARE MULTIVARIATO ---
    st.markdown("### 📊 Andamento complessivo delle variabili numeriche")
    st.line_chart(df.select_dtypes(include="number"))

    # --- GRAFICI DETTAGLIATI PER OGNI VARIABILE ---
    st.markdown("### 📉 Analisi grafica per singola variabile")
    numeriche = df.select_dtypes(include="number").columns

    for col in numeriche:
        fig, ax = plt.subplots()
        ax.plot(df[col], marker='o', color='blue')
        ax.set_title(f"Andamento di {col}")
        ax.set_xlabel("Osservazioni")
        ax.set_ylabel(col)
        st.pyplot(fig)

    # --- MATRICE DI CORRELAZIONE ---
    if len(numeriche) > 1:
        st.markdown("### 🔗 Matrice di correlazione tra variabili numeriche")
        st.write("""
La **matrice di correlazione** misura la relazione statistica tra le variabili numeriche del dataset.
Ogni valore varia da **-1 a +1**:
- Valori vicini a **+1** → correlazione positiva (quando una variabile cresce, cresce anche l’altra)
- Valori vicini a **-1** → correlazione negativa (quando una cresce, l’altra tende a diminuire)
- Valori vicini a **0** → nessuna correlazione significativa

Questa analisi serve a individuare **relazioni utili per decisioni operative o tecniche**, come ad esempio capire se all’aumentare degli accessi aumentano anche gli errori, o se un maggior numero di utenti influisce sul tempo medio di risposta del sistema.
        """)
        corr = df[numeriche].corr()
        st.dataframe(corr.style.background_gradient(cmap='coolwarm', axis=None).format("{:.2f}"))

    # --- ISTOGRAMMI (Distribuzione dei valori) ---
    st.markdown("### 📊 Distribuzione delle variabili")
    for col in numeriche:
        fig, ax = plt.subplots()
        ax.hist(df[col], bins=10, color='skyblue', edgecolor='black')
        ax.set_title(f"Distribuzione di {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Frequenza")
        st.pyplot(fig)

    # --- GRAFICO A TORTA (percentuali medie) ---
    st.markdown("### 🥧 Ripartizione percentuale delle variabili")
    media_valori = df[numeriche].mean()
    fig, ax = plt.subplots()
    ax.pie(media_valori, labels=media_valori.index, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')
    ax.set_title("Ripartizione percentuale delle medie delle variabili")
    st.pyplot(fig)

    # --- RIASSUNTO AUTOMATICO (senza AI) ---
    st.markdown("### 🗒️ Riassunto sintetico dei dati")
    summary = []
    for col in numeriche:
        media = df[col].mean()
        minimo = df[col].min()
        massimo = df[col].max()
        std = df[col].std()
        summary.append(f"- **{col}** → media: {media:.2f}, min: {minimo}, max: {massimo}, deviazione standard: {std:.2f}")
    st.markdown("\n".join(summary))

    # --- MESSAGGIO FINALE ---
    st.success("Analisi completata ✅")
    st.markdown("""
---
### ℹ️ Nota finale
Questo prototipo, sviluppato in **Python con Visual Studio Code** e interfaccia **Streamlit**, dimostra la capacità di:
- raccogliere, elaborare e rappresentare dati in modo chiaro;
- interpretare relazioni tra variabili tramite la matrice di correlazione;
- sintetizzare le informazioni numeriche in grafici e statistiche utili al processo decisionale.

Strumenti di questo tipo possono essere utili nel **Centro Elaborazione Dati** per migliorare l’efficienza e la lettura dei dati operativi.
""")


