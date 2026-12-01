from dataset import df_paradas
import pandas as pd


df_parada_mensal = (
    df_paradas
    .set_index('Data Inic')
    .groupby(pd.Grouper(freq='ME'))['Dur. Prev.']
    .sum()
    .reset_index()
)
df_parada_mensal['Ano'] = df_parada_mensal['Data Inic'].dt.year
df_parada_mensal['Mes'] = df_parada_mensal['Data Inic'].dt.month_name()