import json
import pandas as pd

# Rougher
file_rm = open('dados/RM_j.json')
data_rm = json.load(file_rm)

df_rm = pd.DataFrame.from_dict(data_rm)

#Steckel
file_sm = open('dados/SM_j.json')
data_sm = json.load(file_sm)

df_sm = pd.DataFrame.from_dict(data_sm)

# Bobinadeira Final
file_dc = open('dados/DC_j.json')
data_dc = json.load(file_dc)

df_dc = pd.DataFrame.from_dict(data_dc)

# Fornos SMF
file_smf = open('dados/SMF_j.json')
data_smf = json.load(file_smf)

df_smf = pd.DataFrame.from_dict(data_smf)

# Parametro DCV
file_dcv = open('dados/DCV_j.json')
data_dcv = json.load(file_dcv)

df_dcv = pd.DataFrame.from_dict(data_dcv)

# Falha DCV
file_drive = open('Drive_fault.json')#open('dados/Drive_fault.json')
data_drive = json.load(file_drive)

df_drive = pd.DataFrame.from_dict(data_drive)

# Heating
file_ht = open('dados/HEAT.json')
data_ht = json.load(file_ht)

df_ht = pd.DataFrame.from_dict(data_ht)

# WB3
file_wb = open('dados/WB.json')
data_wb = json.load(file_wb)

df_wb = pd.DataFrame.from_dict(data_wb)

# Falha Vazio
file_vaziodcv = open('dados/vazio.json')
data_vaziodcv = json.load(file_vaziodcv)

df_vaziodcv = pd.DataFrame.from_dict(data_vaziodcv)



# Paradas
file_paradas = open('dados/Parada.json')
data_paradas = json.load(file_paradas)

df_paradas = pd.DataFrame.from_dict(data_paradas)
df_paradas['Data Inic'] = pd.to_datetime(df_paradas['Data Inic'], format='%d/%m/%Y %H:%M')
df_paradas["Dur. Prev."] = (
    df_paradas["Dur. Prev."]
    .fillna("00:00")
    .replace("", "00:00")
)
df_paradas["Dur. Prev."] = pd.to_timedelta(
    df_paradas["Dur. Prev."] + ":00"
)



file_rm.close()
file_sm.close()
file_dc.close()
file_smf.close()
file_dcv.close()
file_drive.close()
file_vaziodcv.close()
file_paradas.close()
file_wb.close()
file_ht.close()