import plotly.express as px
from dataset import df_paradas
from utils import df_parada_mensal
import streamlit as st
import pandas as pd

#############################################################################################
# Tempo de Parada
df_parada_mensal["Horas"] = (
    df_parada_mensal["Dur. Prev."].dt.total_seconds() / 3600
)

grafico_parada_mensal = px.line(
    df_parada_mensal,
    x="Mes",
    y="Horas",
    markers=True,
    color="Ano",
    line_dash="Ano",
    title="Paradas por Mes"
)

grafico_parada_mensal.update_layout(
    yaxis_title="Horas de Parada"
)
#################################################################################################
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

#################################################################################################
# Tempo de Paradas por equipe
# Converter Duração para timedelta
df_paradas["Duração_td"] = pd.to_timedelta(
    df_paradas["Duração"]
    .fillna("00:00")
    .replace("", "00:00") + ":00"
)

# Somar tempo de parada por Equipe
df_tempo_paradas = (
    df_paradas.groupby("Equipe")["Duração_td"]
    .sum()
    .reset_index(name="Tempo Total")
)

# Converter o total para horas decimais
df_tempo_paradas["Horas"] = (
    df_tempo_paradas["Tempo Total"].dt.total_seconds() / 3600
)

grafico_tempo = px.bar(
    df_tempo_paradas,
    x="Equipe",
    y="Horas",
    text="Horas",
    title="Tempo Total de Parada por Equipe",
)

grafico_tempo.update_layout(
    yaxis_title="Horas de Parada"
)

#################################################################################################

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


##########################################################################################
# Grafico por Letra
grafico_letra = px.pie(
    df_paradas,
    names="Letra",
    title="Distribuição de Paradas por Letra",
    hole=0.3
)

grafico_letra.update_traces(
    textinfo="percent+label"
)


###############################################################################################
# Grafico por natureza de Parada

grafico_natureza = px.pie(
    df_paradas,
    names="Natureza",
    title="Distribuição de Paradas por Natureza",
    hole=0.3
)

grafico_natureza.update_traces(
    textinfo="percent+label"
)