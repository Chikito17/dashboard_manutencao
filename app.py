import streamlit as st 
from dataset import df_rm
from dataset import df_sm
from dataset import df_dc
from dataset import df_smf
from dataset import df_wb
from dataset import df_ht


st.set_page_config(layout='wide') # Para usar toda a janela

#st.title('Manutenção LTQ - AGM') # Titulo da aplicacao
st.markdown(
    """
    <h1 style="
        color:#FF5C00;
        text-align:left;
    ">
    Manutenção LTQ - AGM
    </h1>
    """,
    unsafe_allow_html=True
)

st.sidebar.title('Filtros PLC:') # Essa linha cria uma aba removivel com o nome Fitros

filtro_tag = st.sidebar.text_input('Digite a tag') # Adiciona uma caixa de texto na barra lateral
filtro_endereco = st.sidebar.text_input('Digite o Bit') 
filtro_descricao = st.sidebar.text_input('Digite a descricao') 

if filtro_tag:
    #st.session_state.filtro_endereco = "" # Nao funcionou
    df_rm = df_rm[df_rm['Tag'].str.contains(filtro_tag, case=False, na=False)]
    df_sm = df_sm[df_sm['Tag'].str.contains(filtro_tag, case=False, na=False)]
    df_dc = df_dc[df_dc['Tag'].str.contains(filtro_tag, case=False, na=False)]
    df_smf = df_smf[df_smf['Tag'].str.contains(filtro_tag, case=False, na=False)]
    df_wb = df_wb[df_wb['Tag'].str.contains(filtro_tag, case=False, na=False)]
    df_ht = df_ht[df_ht['Tag'].str.contains(filtro_tag, case=False, na=False)]

if filtro_endereco:
    #st.session_state.filtro_tag = "" # Nao funcionou
    df_rm = df_rm[df_rm['SIEMENS'].str.contains(filtro_endereco, case=False, na=False)]
    df_sm = df_sm[df_sm['SIEMENS'].str.contains(filtro_endereco, case=False, na=False)]
    df_dc = df_dc[df_dc['SIEMENS'].str.contains(filtro_endereco, case=False, na=False)]
    df_smf = df_smf[df_smf['SIEMENS'].str.contains(filtro_endereco, case=False, na=False)]
    df_wb = df_wb[df_wb['GE'].str.contains(filtro_endereco, case=False, na=False)]
    df_ht = df_ht[df_ht['GE'].str.contains(filtro_endereco, case=False, na=False)]

if filtro_descricao:
    df_rm = df_rm[df_rm['Descrição'].str.contains(filtro_descricao, case=False, na=False)]
    df_sm = df_sm[df_sm['Descrição'].str.contains(filtro_descricao, case=False, na=False)]
    df_dc = df_dc[df_dc['Descrição'].str.contains(filtro_descricao, case=False, na=False)]
    df_smf = df_smf[df_smf['Descrição'].str.contains(filtro_descricao, case=False, na=False)]
    df_wb = df_wb[df_wb['Descrição'].str.contains(filtro_descricao, case=False, na=False)]
    df_ht = df_ht[df_ht['Descrição'].str.contains(filtro_descricao, case=False, na=False)]

    

aba1, aba2, aba3, aba4, aba5, aba6 = st.tabs(['Rougher', 'Steckel', 'Bob. Final','Fornos SMF', 'WB3', 'Heating'])

with aba1:
    st.dataframe(df_rm)

with aba2:
    st.dataframe(df_sm)

with aba3:
    st.dataframe(df_dc)

with aba4:
    st.dataframe(df_smf)

with aba5:
    st.dataframe(df_wb)

with aba6:
    st.dataframe(df_ht)


    
    
    
    