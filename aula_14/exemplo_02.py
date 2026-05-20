import pandas as pd
import numpy as np
import os

os.system('cls')

df_planilha_custos = pd.read_csv('planilha_de_custos.csv')

print('\n Dados Obtidos')
print(200 * '=')
print(df_planilha_custos.head())

# PREPARANDO OS DADOS 
# CRIANDO UMA NOVA COLUNA
# VALOR + VALOR * PORCENTAGEM

df_planilha_custos['Custo Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] + (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos ['Imposto (%)'] / 100)  + df_planilha_custos['Frete (R$)'] + df_planilha_custos['Taxa Operacional (R$)'] # valor + valor * 6%
)

# Uso da biblioteca numpy
#==========================================
array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])
print(array_custo_total)


media =  np.mean(array_custo_total)
print(f'Média dos custos {media:.2f}')

mediana = np.median(array_custo_total)
print(f'\Mediana dos custos {mediana:.2f}')

#=====================================================
#quartis 
q1 = np.quantile(array_custo_total, 0.25) # 25%
q2 = np.quantile(array_custo_total, 0.50) # 50%
q3 = np.quantile(array_custo_total, 0.75) # 75%

print('\n Média de Posição.')
print(30 * '=')
print(f'Q1:{q1}')
print(f'Q2:{q2}')
print(f'Q3:{q3}')