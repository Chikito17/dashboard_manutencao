import plotly.express as px
from dataset import df_paradas
from utils import df_parada_mensal
import streamlit as st
import pandas as pd

# Converter Duração para tempo
df_paradas["Duração_td"] = pd.to_timedelta(df_paradas["Duração"] + ":00")

# Somar todas as paradas
tempo_total = df_paradas["Duração_td"].sum()

grafico_parada_mensal = px.line(
    df_parada_mensal,
    x="Mes",
    y=tempo_total,
    markers=True,
    color="Ano",
    line_dash="Ano",
    title="Paradas por Mes"
)

grafico_parada_mensal.update_layout(
    yaxis_title="Parada (h)"
)


# Quantidade de paradas por Equipe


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
    df_paradas.groupby("Equipe")["Duração (decimal)"]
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



# Parada por Equipamento

df_qtd_paradas_eq = (
    df_paradas.groupby("Parada")
      .size()
      .reset_index(name="Quantidade")
)


grafico_qtd_eq = px.bar(
    df_qtd_paradas_eq,
    x="Parada",
    y="Quantidade",
    text="Quantidade",
    title="Quantidade de Paradas por Equipamento",
    labels={
        "Quantidade": "Quantidade de Paradas",
        "Parada": "Parada"
    }
)

grafico_qtd_eq.update_traces(textposition="outside")

