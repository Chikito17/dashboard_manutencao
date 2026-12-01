import streamlit as st 
from graficos import grafico_tempo, grafico_qtd, grafico_qtd_eq, grafico_parada_mensal, grafico_letra, grafico_natureza

st.title('Indices de Paradas LTQ') # Titulo da aplicacao

st.plotly_chart(grafico_parada_mensal, 
    width='stretch')
            

st.plotly_chart(
    grafico_tempo,
    use_container_width=True
)

  
st.plotly_chart(
    grafico_qtd,
    use_container_width=True
)

st.plotly_chart(
    grafico_qtd_eq,
    use_container_width=True
)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(
        grafico_letra, 
        use_container_width=True)
    

with col2:
    st.plotly_chart(
        grafico_natureza, 
        use_container_width=True)
