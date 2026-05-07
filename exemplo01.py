
import pandas as pd
dados = {
     'cargos': ['assistencia','auxiliar','gerente'], 
     'salarios': [2500, 1800, 7500]
     }

print(dados)
print(type(dados))

df_dados = pd.DataFrame(dados)
print(df_dados)

print('\nprintando os cargos')
print(df_dados['cargos'])
print('\nprintando os salarios')
print(df_dados['salarios'])

