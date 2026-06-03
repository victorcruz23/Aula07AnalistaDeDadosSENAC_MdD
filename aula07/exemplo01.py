import pandas as pd 
import numpy as np 


try:
    print ("Obtendo os dados...")

    ENDERECO_DADOS = "https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv"


    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=";", encoding= "iso-8859-1")
    # print (df_ocorrencias.head())


    df_roubo_veiculo = df_ocorrencias[["munic", "roubo_veiculo",]]

    # print (df_roubo_veiculo.head())

    df_roubo_veiculo = df_roubo_veiculo.groupby("munic", as_index=False)["roubo_veiculo"].sum()

    df_roubo_veiculo = df_roubo_veiculo.sort_values(by="roubo_veiculo", ascending=False)

    # print (df_roubo_veiculo)

except Exception as e:
    print (f"Erro ao obter os dados {e}")
    exit()

try:
    print ("Obtendo informação dos veículos...")
    array_roubo_veiculo = np.array (df_roubo_veiculo["roubo_veiculo"])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median (array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo)



    print (f"A media é {media_roubo_veiculo}")
    print (f"A mediana é {mediana_roubo_veiculo}")
    print (f"A distancia entre elas é {distancia}")

    Q1 = np.quantile (array_roubo_veiculo, 0.25)
    Q2 = np.quantile (array_roubo_veiculo, 0.50)
    Q3 = np.quantile (array_roubo_veiculo, 0.75)

    print (f"Primeiro quartil é {Q1}")
    print (f"Segundo quartil é {Q2}")
    print (f"Terceiro quartil é {Q3}")
    
    


except Exception as e:
    print(f"Erro ao calcular a informação...{e}")