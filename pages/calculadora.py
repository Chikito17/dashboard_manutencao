import streamlit as st 

with st.sidebar.expander('Sinal 4 a 20 (mA)'):
    sinal = st.slider('Sinal de Entrada', 0.0, 20.0, 0.0, 0.1)

col1, col2 = st.columns(2)

with col1:
    r_min = float(st.number_input("Range Min"))
    r_max = float(st.number_input("Range Max"))
    valor_ma = ((sinal - r_min) / 16.0) * r_max

with col2:
    st.metric('Sinal Convertido', valor_ma)
