import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 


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


    print ("\n Medidas de verificação")
    print (40*"-")
    print (f"A media é {media_roubo_veiculo}")
    print (f"A mediana é {mediana_roubo_veiculo}")
    print (f"A distancia entre elas é {distancia}")

    Q1 = np.quantile (array_roubo_veiculo, 0.25)
    Q2 = np.quantile (array_roubo_veiculo, 0.50)
    Q3 = np.quantile (array_roubo_veiculo, 0.75)

    print ("\n Quartis")
    print (40*"-")    
    print (f"Primeiro quartil é {Q1}")
    print (f"Segundo quartil é {Q2}")
    print (f"Terceiro quartil é {Q3}")
    
    


except Exception as e:
    print(f"Erro ao calcular a informação...{e}")

# verificar medidas de dispersao
    
try:
    #verificar amplitude total = maior_valor - menor_valor / 
    # Quanto mais próximo do zero, maior a homogeneidade dos dados
    # Caso seja 0, todos os dados sao iguais
    # Quanto mais proximo do maior valor, maior a dispersão
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)

    amplitude = maximo - minimo
    print ("\n Medidas de dispersão")
    print (40*"-")
    print (f"O valor máximo é {maximo}")
    print (f"O valor mínimo é {minimo}")
    print (f"A Amplitude Total é {amplitude}")




except Exception as e:
    print(f"Erro ao calcular os Outliers...{e}")
    exit()



#verificar os outliers

try:

# IQR = InterQuartilRange
# É a amplitude dos dados mais centrais = Q3 - Q1
    Q1 = np.quantile (array_roubo_veiculo, 0.25)
    Q3 = np.quantile (array_roubo_veiculo, 0.75)

    IQR = Q3 - Q1

    Outliers_min = Q1 - (1.5 * IQR)
    Outliers_max = Q3 + (1.5 * IQR)

    df_roubo_veiculo_superiores = df_roubo_veiculo[df_roubo_veiculo["roubo_veiculo"] > Outliers_max]
    df_roubo_veiculo_inferiores = df_roubo_veiculo[df_roubo_veiculo["roubo_veiculo"] < Outliers_min]
    
    
    print ("\n Quartis e IQR")
    print (40*"-")
    print (f"IQR é {IQR}")
    
    if len (df_roubo_veiculo_superiores) == 0:
        print ("Nao existe outliers superior")
    else:
        print (f"Outliers superiores são: {df_roubo_veiculo_superiores}")
    if len (df_roubo_veiculo_inferiores) == 0:
        print ("Nao existe outliers inferiores")
    else:
        print (f"Outliers inferiores são: {df_roubo_veiculo_inferiores}")


except Exception as e:
    print(f"Erro ao calcular os Outliers...{e}")
    exit()


# visualizando os dados

try:
    # mostrando cidades com maiores roubos
    # plt.figure (figsize=(16, 8))
    plt.subplots(2, 1, figsize=(16, 8))

    # subplot 1
    
    plt.subplot(2, 1, 1) 
    df_roubo_veiculo_superiores = df_roubo_veiculo_superiores.sort_values(by="roubo_veiculo", ascending=True)
    plt.barh(df_roubo_veiculo_superiores["munic"], df_roubo_veiculo_superiores["roubo_veiculo"])
    plt.title("Cidades com mais roubos")

    #subplot 2
    plt.subplot(2, 1, 2) 
    df_roubo_veiculo_inferiores = df_roubo_veiculo_inferiores.sort_values(by="roubo_veiculo", ascending=True)
    plt.barh(df_roubo_veiculo_inferiores["munic"], df_roubo_veiculo_inferiores["roubo_veiculo"])
    plt.title("Cidades com menores roubos")


    plt.show()



except Exception as e:
    print(f"Erro ao plotar graficos...{e}")
    exit()

