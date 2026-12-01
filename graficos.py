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
    color="Equipe",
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
    color="Equipe"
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
# Converter Duração para horas decimais
df_paradas["Horas"] = (
    pd.to_timedelta(
        df_paradas["Duração"]
        .fillna("00:00")
        .replace("", "00:00") + ":00"
    )
    .dt.total_seconds() / 3600
)


# Tempo de parada por Letra
df_letra = (
    df_paradas.groupby("Letra")["Horas"]
    .sum()
    .reset_index()
)

grafico_letra = px.pie(
    df_letra,
    names="Letra",
    values="Horas",
    title="Tempo de Parada por Letra",
    hole=0.35
)

grafico_letra.update_traces(
    textinfo="percent+label+value"
)

###########################################################################################
# Tempo de parada por Natureza
# Soma das horas por Natureza
df_natureza = (
    df_paradas.groupby("Natureza")["Horas"]
    .sum()
    .reset_index()
)

# Calcula percentual
total_horas = df_natureza["Horas"].sum()

df_natureza["Percentual"] = (
    df_natureza["Horas"] / total_horas
)

# Agrupa valores menores que 5% como Outros
df_natureza.loc[
    df_natureza["Percentual"] < 0.05,
    "Natureza"
] = "Outros"

# Soma novamente após agrupar
df_natureza = (
    df_natureza.groupby("Natureza")["Horas"]
    .sum()
    .reset_index()
)

grafico_natureza = px.pie(
    df_natureza,
    names="Natureza",
    values="Horas",
    title="Tempo de Parada por Natureza",
    hole=0.35
)

grafico_natureza.update_traces(
    textinfo="percent+label"
)