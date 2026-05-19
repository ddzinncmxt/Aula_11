import pandas as pd

dados = {
  'Filmes': ['filme 1', 'filme 2', 'filme 3'],
  'Estréia': [1990, 1997, 2008],
  'Gênero': ['comédia', 'ação', 'ficcão científica']
}
print(dados)
print(type(dados))

df_dados = pd.DataFrame(dados)
print(dados)
print('\nPrintando filmes: ')
print(df_dados['Filmes'])  
print('\nPrintando Data de estréia: ') 
print(df_dados['Estréia'])  
print('\nPrintando gênero: ')
print(df_dados['Gênero'])


