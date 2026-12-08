import streamlit as st 
import math

st.markdown(
    """
    <h1 style="
        color:#FF5C00;
        text-align:left;
    ">
    Conversão de Sinais
    </h1>
    """,
    unsafe_allow_html=True
)

aba1, aba2, aba3, aba4, aba5, aba6 = st.tabs(
    ['Analógicos', 'Motores', 'Temperatura', 'Pressão', 'Vazão', 'Força']
)

with aba1:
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
            valor_ma = (((sinal - s_min) / (s_max - s_min)) ) * ((r_max - r_min)) + r_min
        else: valor_ma = 0.0

    with col2:
        st.metric('Unidade de Engenharia', f'{valor_ma:.2f}')

###################### MOTORES ##############################

with aba2:
    st.title('Velocidade do Motor')
    colrot1, colrot2, colrot3 = st.columns(3)
    with colrot1:
        
        rpm = float(st.number_input("Frequência"))
        polo = float(st.number_input("Polos"))
        if (rpm and polo) != 0.0:
            rotacao = (120.0 * rpm) / polo
            rads = rotacao * 0.10472
        else:
            rotacao = 0.0
            rads = 0.0

    
    with colrot2:
        st.metric("RPM",f'{rotacao:.2f}')
    with colrot3:
        st.metric("Rad/s", f'{rads:.2f}')

    cold1, cold2, cold3 = st.columns(3)
    with cold1:
        raio = float(st.number_input("Raio"))
        rot = float(st.number_input("Rotacao"))
        if (raio and rot) !=0:
            velmetros = float(2 * 3.14159 * raio * (rot/60))
            velkm = float((2 * 3.14159 * raio * (rot/60)*3.6))
        else:
            velmetros = 0.0
            velkm = 0.0
    with cold2:
        st.metric('Velocidade', f'{velmetros:.2f} m/s')
    with cold3:
        st.metric('Velocidade', f'{velkm:.2f} Km/h')
    st.title('Motor CC') 
    colr1, colr2 = st.columns(2)
    with colr1:
        ea = float(st.number_input('Tensao de Arm.'))
        ia = float(st.number_input('Corrente de Arm'))
        ra = float(st.number_input('Resistencia de Arm'))
        fl = float(st.number_input('Fluxo'))
        k = float(st.number_input('Const. K'))
        if (fl and k) != 0:
            vel = (ea - (ia*ra))/(fl*k)
        else:
            vel = 0.0 
    with colr2:
        st.metric('Velocidade Motor CC', f'{vel} RPM')
    st.title('Potência KW/CV')
    pot1, pot2 = st.columns(2)
    with pot1:
        cv = float(st.number_input('Potência em CV'))
        if cv !=0:
            kw = cv * 0.7355
        else:
            kw = 0.0
    with pot2:
        st.metric('Potência', f'{kw:.2f} KW')

    pot, pott = st.columns(2)
    with pot:
        kil = float(st.number_input('Potência em KW'))
        if kil !=0:
            cev = kil * 1.35962
        else:
            cev = 0.0
    with pott:
        st.metric('Potência KW', f'{cev:.2f} CV')
########################   TEMPERATURAS ##########################################
with aba3:
    st.title('Sinal PT100')
    colpt1, colpt2 = st.columns(2)
    with colpt1:
        ro = 100.0
        a = 3.9083e-3
        b = -5.775e-7
        pt = float(st.number_input('Resistencia'))
        kc= 1 - (pt/ro)
        delta = ((a*a)- 4 * b * kc)
        if pt !=0:
            ptcem = (-a + math.sqrt(delta))/(2 * b)
        else:
            ptcem = 0.0
    with colpt2:
        st.metric('PT100', f'{ptcem:.2f} °c')
    
    st.title('°c em F')
    colc1, colc2 = st.columns(2)
    with colc1:
        celc = float(st.number_input('°c'))
        if celc != 0:
            far = (celc * (9/5)) + 32
        else:
            far = 0.0
    with colc2:
        st.metric('Temperatura', f'{far:.2f} F')

    st.title('F em °c')
    farc1, farc2 = st.columns(2)
    with farc1:
        farenh = float(st.number_input('F'))
        if farenh != 0:
            celci = (farenh - 32) / 1.8
        else:
            celci = 0.0
    with farc2:
        st.metric('Temperatura', f'{celci:.2f} °c')

    st.title('°c em K')
    c1, c2 = st.columns(2)
    with c1:
        ce1 = float(st.number_input('c'))
        if ce1 != 0:
            celci = ce1 + 273.15
        else:
            celci = 0.0
    with c2:
        st.metric('Temperatura', f'{celci:.2f} K')

    st.title('K em °c')
    k1, k2 = st.columns(2)
    with k1:
        ke1 = float(st.number_input('K'))
        if ke1 != 0:
            kelv = ke1 - 273.15
        else:
            kelv = 0.0
    with k2:
        st.metric('Temperatura', f'{kelv:.2f} °c')

####################   PRESSAO  ############################################
with aba4:
    st.title('Bar em PSI')
    bar1, bar2 = st.columns(2)
    with bar1:
        br = float(st.number_input('Pressão Bar-PSI'))
        if br != 0.0:
            psi = br * 14.5038
        else:
            psi = 0.0

    with bar2:
        st.metric('PSI', f'{psi:.2f} PSI')

    st.title('Bar em Kgf/cm2')
    ba1, ba2 = st.columns(2)
    with ba1:
        ba = float(st.number_input('Pressão Bar-kgf/cm2'))
        if ba != 0.0:
            kg = ba * 14.5038
        else:
            kg = 0.0

    with ba2:
        st.metric('PSI', f'{kg:.2f} Kgf/cm2')

    st.title('Bar em Pa')
    baa1, baa2 = st.columns(2)
    with baa1:
        b = float(st.number_input('Pressão Bar-Pa'))
        if b != 0.0:
            pa = b * 100000
        else:
            pa = 0.0

    with baa2:
        st.metric('PSI', f'{pa:.2f} Pa')

    st.title('Bar em mmca')
    baar1, baar2 = st.columns(2)
    with baar1:
        baaa = float(st.number_input('Pressão Bar-mmca'))
        if baaa != 0.0:
            mmca = baaa * 10197.16
        else:
            mmca = 0.0

    with baar2:
        st.metric('mmca', f'{mmca:.2f} mmca')

####################### Vazao  ##################################################
with aba5:
    st.title('Vazão m3/h-l/s')
    vaz1, vaz2 = st.columns(2)
    with vaz1:
        va = float(st.number_input('Vazão m3/h'))
        if va != 0.0:
            ls = va * 0.277
        else:
            ls = 0.0

    with vaz2:
        st.metric('Vazão l/s', f'{ls:.2f} l/s')

    st.title('Vazão l/s-m3/h')
    va1, va2 = st.columns(2)
    with va1:
        lsec = float(st.number_input('Vazão l/s'))
        if lsec != 0.0:
            mh = lsec / 0.277
        else:
            mh = 0.0

    with va2:
        st.metric('Vazão m3/h', f'{mh:.2f} m3/h')

################# Força   ###########################################
with aba6:
    st.title('Força T-KN')
    forc1, forc2 = st.columns(2)
    with forc1:
        to = float(st.number_input('Força em T'))
        if to != 0.0:
            kn = to * 9.80665
        else:
            kn = 0.0

    with forc2:
        st.metric('Força', f'{kn:.2f} KN')

    st.title('Força KN-T')
    foc1, foc2 = st.columns(2)
    with foc1:
        kil = float(st.number_input('Força em KN'))
        if kil != 0.0:
            ton = kil / 9.80665
        else:
            ton = 0.0

    with foc2:
        st.metric('Força', f'{ton:.2f} T')





