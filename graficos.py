import plotly.express as px
from utils import df_paradas
import streamlit as st
import pandas as pd

#grafico_parada_mensal = px.line(
#    df_parada_mensal,
#   x= 'Mes',
#   y='Duração',
#    markers= True,
#    range_y=(0, df_parada_mensal.max()),
#    color= 'Ano',
#    line_dash= 'Ano',
#    title= 'Parada Mensal'
#)

#grafico_parada_mensal.update_layout(yaxis_title = 'Parada')

# Ler arquivo JSON
#df = pd.read_json("paradas.json")


# Conferir dados
st.write(df)


# ===========================
# Quantidade de paradas
# por Equipe
# ===========================

df_qtd_paradas = (
    df_paradas.groupby("Equipe")
      .size()
      .reset_index(name="Quantidade")
)


grafico_qtd = px.bar(
    df_qtd_paradas,
    x="Equipe",
    y="Quantidade",
    text="Quantidade",
    title="Quantidade de Paradas por Equipe",
    labels={
        "Quantidade": "Quantidade de Paradas",
        "Equipe": "Equipe"
    }
)

grafico_qtd.update_traces(textposition="outside")


# ===========================
# Soma da duração
# por Equipe
# ===========================

df_tempo_paradas = (
    df_paradas.groupby("Equipe")["Duração"]
      .sum()
      .reset_index(name="Tempo Total")
)


grafico_tempo = px.bar(
    df_tempo_paradas,
    x="Equipe",
    y="Tempo Total",
    text="Tempo Total",
    title="Tempo Total de Parada por Equipe",
    labels={
        "Tempo Total": "Tempo de Parada",
        "Equipe": "Equipe"
    }
)


grafico_tempo.update_traces(textposition="outside")


