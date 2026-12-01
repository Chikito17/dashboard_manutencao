import streamlit as st 

with st.sidebar.expander('Sinal 4 a 20 (mA)'):
    sinal = st.slider('Sinal de Entrada', 0.0, 20.0, 0.0, 0.1)

col1, col2 = st.columns(2)

with col1:
    r_min = st.number_input("Range Min", value=4.0, step=0.5)
    r_max = st.number_input("Range Min", value=20.0, step=0.5)
    valor_ma = ((sinal - r_min) / 16.0) * r_max
    st.metric('Sinal Convertido', valor_ma)
