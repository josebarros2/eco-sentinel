import streamlit as st
import pandas as pd
import plotly.express as px
import os


st.set_page_config(page_title="Eco-Sentinel Dashboard", layout="wide")

st.title("🌍 Eco-Sentinel: Monitoramento Global de Poluição")
st.markdown("---")

DATA_PATH = "data/historico_poluicao.csv"

if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
    
    st.sidebar.header("Filtros do Dashboard")
    opcoes = st.sidebar.multiselect(
        "Selecione as classificações:",
        options=df['classificacao'].unique(),
        default=df['classificacao'].unique()
    )
    df_filtrado = df[df['classificacao'].isin(opcoes)]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Registros", len(df))
    col2.metric("Pior AQI Registrado", f"Nível {df['aqi'].max()}")
    col3.metric("Última Medição", df['classificacao'].iloc[-1])

    
    st.subheader("📍 Localização das Coletas")
   
    fig_mapa = px.scatter_mapbox(df_filtrado, 
                                lat="latitude", 
                                lon="longitude", 
                                hover_name="classificacao", 
                                hover_data=["aqi", "co"],
                                color="aqi",
                                size="aqi",
                                zoom=1, 
                                height=400)
    fig_mapa.update_layout(mapbox_style="open-street-map")
    fig_mapa.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig_mapa, use_container_width=True)
    
    st.subheader("📊 Comparativo Químico (CO, NO2, O3)")
    fig_bar = px.bar(df_filtrado, x='data_hora', y=['co', 'no2', 'o3'], barmode='group')
    st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("📋 Histórico Completo")
    st.dataframe(df_filtrado, use_container_width=True)
    
else:
    st.error("Arquivo de dados não encontrado!")