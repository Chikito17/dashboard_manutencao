import streamlit as st 
from graficos import grafico_parada_mensal

st.title('Indices de Manutenção LTQ - AGM') # Titulo da aplicacao

st.dataframe(grafico_parada_mensal)