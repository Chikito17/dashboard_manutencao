import streamlit as st 

st.markdown(
    """
    <h1 style="
        color:#FF5C00;
        text-align:left;
    ">
    Conversão de Sinais Analógicos em Unidade de Engenharia
    </h1>
    """,
    unsafe_allow_html=True
)

st.title('Corrente 4 a 20 mA - AGM') # Titulo da aplicacao
with st.sidebar.expander('4 a 20(mA)'):
    sinal = st.slider('Sinal de Entrada', 4.0 ,20.0, 4.0, 0.1 )

col1, col2 = st.columns(2)

with col1:
    r_min = float(st.number_input("Range Min"))
    r_max = float(st.number_input("Range Max"))
    valor_ma = ((sinal - 4) / 16.0) * (r_max - r_min)

with col2:
    st.metric('Sinal Convertido', valor_ma)
