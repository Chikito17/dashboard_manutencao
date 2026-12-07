import streamlit as st
from dataset import df_dcv
from dataset import df_drive
from dataset import df_vaziodcv

st.markdown(
    """
    <h1 style="
        color:#FF5C00;
        text-align:left;
    ">
    Acionamentos
    </h1>
    """,
    unsafe_allow_html=True
)

#################### Codigo para os Paramentros
st.sidebar.title('Filtro DCV:')
filtro_desc = st.sidebar.text_input('Digite o Parâmetro')

# Mantém o original intacto e trabalha numa cópia
df_filtrado = df_dcv.copy()

if filtro_desc:
    df_filtrado = df_filtrado[df_filtrado['grupo'] == filtro_desc]
    

##################### Codigo para as Falhas
st.sidebar.title('Codigo de Falha:')
filtro_falha = st.sidebar.text_input('Digite o codigo')

# Mantém o original intacto e trabalha numa cópia
df_falha = df_drive.copy()

if filtro_falha:
    df_falha = df_falha[df_falha['Código'] == filtro_falha]
    
              
  
aba1, aba2 = st.tabs(['Parametros', 'Codigo de Falhas'])

with aba1:
    st.dataframe(df_filtrado)
    

# with aba2:

#     try: 
        
#         if filtro_falha:
            
#             st.metric('Codigo', f"{df_falha['Código'].item()} | {df_falha['Drive'].item()}")
#             st.subheader("Descrição da falha")
#             linha = df_falha.iloc[0]
#             st.write(linha["Descrição"])
#             with st.expander("Procedimento de correção"):
#                 st.text(linha["O que fazer"])
#         #else:
#             #st.dataframe(df_vaziodcv)
        
#     except:
#          st.dataframe(df_vaziodcv)

with aba2:

    if filtro_falha:

        if df_falha.empty:
            st.warning("Código não encontrado.")

        else:
            linha = df_falha.iloc[0]

            st.metric("Código", linha["Código"])
            st.metric("Modelo", linha["Drive"])
            

            st.subheader("Descrição da falha")
            st.write(linha["Descrição"])

            with st.expander("Procedimento de correção"):
                st.write(linha["O que fazer"])

    else:
        st.dataframe(df_vaziodcv)
        
  



        
        
        
       
              
    
    
  