import pandas as pd
from pathlib import Path

#rutas de acceso
carpeta = Path(r"C:\Paradigmas\Consolidar")
ruta_de_retorno = Path(r"C:\Paradigmas\Paradigmas_Final.xlsx")
data = carpeta.glob("*.xlsx")

#Bucle que itera los archivos para añadirlos a un array y añadir una columna del nombre origen
def iterar_data(data):
    #array vacio
    dataframe = []
    for archivo in data:
        df = pd.read_excel(archivo)
        #Nombre origen del archivo excel
        df["Nombre Archivo"] = archivo.name
        dataframe.append(df)
    return dataframe

#Concatena el array retornado
def obtener_dataframe_final(data):
    dataframe = iterar_data(data)
    return pd.concat(dataframe, ignore_index=True)

#ejecucion del programa
dataframe_final = obtener_dataframe_final(data)
print(dataframe_final.head())

#Retorna el excel concatenado en un ruta
dataframe_final.to_excel(ruta_de_retorno, index=False)