import streamlit as st 
from graficos import grafico_tempo, grafico_qtd

st.title('Indices de Paradas LTQ - AGM') # Titulo da aplicacao


col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
    grafico_tempo,
    use_container_width=True
)

    with col2:
        st.plotly_chart(
            grafico_qtd,
            use_container_width=True
        )
