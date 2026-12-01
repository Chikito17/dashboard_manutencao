import streamlit as st 

st.markdown(
    """
    <h1 style="
        color:#FF5C00;
        text-align:left;
    ">
    Conversão de Sinais Analógos em Unidade de Engenharia
    </h1>
    """,
    unsafe_allow_html=True
)


with st.sidebar.expander('Corrente (mA)'):
    sinal = st.slider('Sinal de Entrada', 0.0, 20.0, 0.0, 0.1)

col1, col2 = st.columns(2)

with col1:
    r_min = float(st.number_input("Range Min"))
    r_max = float(st.number_input("Range Max"))
    valor_ma = ((sinal - r_min) / 16.0) * (r_max - r_min)

with col2:
    st.metric('Sinal Convertido', valor_ma)
