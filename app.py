import streamlit as st
import pandas as pd
import joblib

# LOGIN SIMPLES
def login():
    st.sidebar.title("Login")
    user = st.sidebar.text_input("Usuário")
    pwd = st.sidebar.text_input("Senha", type="password")
    return user == "admin" and pwd == "1234"

if not login():
    st.warning("Acesso restrito")
    st.stop()

st.markdown("## 📌 Navegação Rápida")

menu = st.tabs([
    "📊 Visão Geral",
    with menu[0]:
    st.subheader("Visão Geral do Sistema")

    perda_media = df["perda_percentual"].mean()
    volume_perdido = df["perda_m3"].sum()
    custo_total = df["custo_perda"].sum()
    economia = custo_total * 0.15

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📉 Perda Média (%)", f"{perda_media:.1f}%")
    c2.metric("💧 Volume Perdido (m³)", f"{volume_perdido:,.0f}")
    c3.metric("💰 Custo Total (R$)", f"{custo_total:,.2f}")
    c4.metric("✅ Economia Potencial (R$)", f"{economia:,.2f}")

    st.info("Indicadores consolidados para apoio à decisão estratégica.")

    "🧠 Simulação",
    "📈 Histórico",
    "🏭 Setores"
])
st.set_page_config("Sistema de Controle de Perdas", layout="wide")

modelo = joblib.load("model/modelo_perdas.pkl")
df = pd.read_csv("data/fato_perdas.csv")

st.title("💧 Sistema Inteligente de Controle de Perdas")

# SIDEBAR
st.sidebar.header("Simulação de Cenário")
consumo = st.sidebar.slider("Consumo estimado (m³)", 500, 3000, 1500)
pressao = st.sidebar.slider("Pressão média (mca)", 20, 60, 35)
idade = st.sidebar.slider("Idade da rede (anos)", 1, 50, 20)

entrada = pd.DataFrame([{
    "consumo_estimado_m3": consumo,
    "pressao_media": pressao,
    "idade_media_rede": idade
}])

perda = modelo.predict(entrada)[0]
custo = consumo * (perda / 100) * 0.5

col1, col2 = st.columns(2)
col1.metric("📉 Perda Prevista (%)", f"{perda:.2f}")
col2.metric("💰 Custo Estimado (R$)", f"{custo:,.2f}")

# GRÁFICOS
st.subheader("📊 Histórico de Perdas")
df["data"] = pd.to_datetime(df["data"])
st.line_chart(df.groupby("data")["perda_percentual"].mean())

st.subheader("📍 Ranking por Setor")
st.bar_chart(df.groupby("setor")["perda_percentual"].mean())
