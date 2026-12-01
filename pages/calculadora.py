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

st.title('Configure os Ranges do Sinal') 
with st.sidebar.expander('Corrente/Tensão'):
    sinal = st.slider('Sinal', -20.0 , 20.0, 1.0, 0.5 )

col1, col2 = st.columns(2)

with col1:
    s_min = float(st.number_input("Sinal Min"))
    s_max = float(st.number_input("Sinal Max"))
    r_min = float(st.number_input("Range Min"))
    r_max = float(st.number_input("Range Max"))
    if (r_max !=0) and (s_max - s_min) > 0:
        valor_ma = ((sinal - s_min) / (s_max - s_min)) * (r_max - r_min)
    else: valor_ma = 0.0

with col2:
    st.metric('Unidade de Engenharia', valor_ma)
