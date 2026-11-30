import streamlit as st 
from graficos import grafico_tempo, grafico_qtd, grafico_qtd_eq, grafico_parada_mensal

st.title('Indices de Paradas LTQ') # Titulo da aplicacao


#col1, col2 = st.columns(2)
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
