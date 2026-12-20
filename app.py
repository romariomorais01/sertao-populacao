import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="População em Dados",
    page_icon="📊",
    layout="wide"
)

st.title("📊 População em Dados")
st.subheader("Análise populacional do Sertão Paraibano")

st.info(
    "Comparação entre o Censo 2022 e as estimativas "
    "populacionais de 2026."
)

# Dados coletados
dados = {
    "Município": [
        "São João do Rio do Peixe",
        "Cajazeiras",
        "Sousa"
    ],
    "2022": [17964, 63239, 67259],
    "2026": [18531, 66976, 70247]
}

df = pd.DataFrame(dados)

# Cálculos
df["Variação absoluta"] = df["2026"] - df["2022"]

df["Variação (%)"] = (
    df["Variação absoluta"] / df["2022"] * 100
)

# Filtro
st.sidebar.header("Filtros")

municipios = st.sidebar.multiselect(
    "Selecione os municípios",
    options=df["Município"].tolist(),
    default=df["Município"].tolist()
)

df_filtrado = df[df["Município"].isin(municipios)]

if df_filtrado.empty:
    st.warning("Selecione pelo menos um município.")
    st.stop()

# Indicadores
st.header("Indicadores gerais")

col1, col2, col3 = st.columns(3)

pop_2022 = df_filtrado["2022"].sum()
pop_2026 = df_filtrado["2026"].sum()
variacao = (pop_2026 - pop_2022) / pop_2022 * 100

col1.metric("População 2022", f"{pop_2022:,}")
col2.metric("Estimativa 2026", f"{pop_2026:,}")
col3.metric("Variação percentual", f"{variacao:.2f}%")

# Gráfico comparativo
st.header("Comparação populacional")

df_longo = df_filtrado.melt(
    id_vars="Município",
    value_vars=["2022", "2026"],
    var_name="Ano",
    value_name="População"
)

fig1 = px.bar(
    df_longo,
    x="Município",
    y="População",
    color="Ano",
    barmode="group",
    title="População por município",
    color_discrete_map={
        "2022": "#2563EB",
        "2026": "#16A34A"
    }
)

st.plotly_chart(fig1, use_container_width=True)

# Gráfico percentual
st.header("Variação populacional")

fig2 = px.bar(
    df_filtrado.sort_values("Variação (%)"),
    x="Variação (%)",
    y="Município",
    orientation="h",
    text="Variação (%)",
    title="Variação percentual entre 2022 e 2026"
)

fig2.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(fig2, use_container_width=True)

# Tabela
st.header("Dados utilizados")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)

# Download
csv = df_filtrado.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    "📥 Baixar dados em CSV",
    data=csv,
    file_name="populacao_sertao.csv",
    mime="text/csv"
)

st.caption(
    "Fonte: dados populacionais informados pelo autor, "
    "com referência ao IBGE. "
    "2022: Censo Demográfico. "
    "2026: estimativas populacionais."
)