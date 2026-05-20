import pandas as pd
import numpy as np
import os 

os.system('cls')

df_planilha_moveis = pd.read_csv('planilha_moveis.csv')

print(df_planilha_moveis.head())

df_planilha_moveis['Custo Total (R$)'] = (df_planilha_moveis['Vendidos']) * (df_planilha_moveis['Preco'])

print()
print(200 * '=')
print()
moveis_total_arrecadado = np.array(df_planilha_moveis['Custo Total (R$)'])
media = np.mean(moveis_total_arrecadado)
print(f'Média: {media}.')
mediana = np.median(moveis_total_arrecadado)
print(f'Mediana: {mediana}.')
print()
q1 = np.quantile(moveis_total_arrecadado, 0.25) 
q2 = np.quantile(moveis_total_arrecadado, 0.50) 
q3 = np.quantile(moveis_total_arrecadado, 0.75) 

print(f'Os menores valores das vendas :{q1}')
print(f'a Mediana da venda :{q2}')
print(f'As maiores valores das vendas :{q3}')

m = df_planilha_moveis['Custo Total (R$)'].min
print(m)