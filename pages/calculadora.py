import streamlit as st 

with st.sidebar.expander('Sinal 4 a 20 (mA)'):
    sinal = st.slider('Sinal de Entrada', 0.0, 20.0, 0.0, 0.1)

col1, col2 = st.columns(2)

with col1:
    r_min = float(st.text_input('Range Min',label_visibility='collapsed'))
    r_max = float(st.text_input('Range Max',label_visibility='collapsed'))
    valor_ma = ((sinal - r_min) / 16) * r_max
    st.metric('Sinal Convertido',)
