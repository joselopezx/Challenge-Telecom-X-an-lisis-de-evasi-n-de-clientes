import pandas as pd

df = pd.read_json('Graficos/Desafio/TelecomX_Data.json')

print(f'---------DF INFO--------\n{df.info()}')
print(f'---------DF TYPES-------\n{df.dtypes}')
# Cuenta cuántos nulos hay por cada columna
print(f'---------DATOS NULOS----\n{df.isnull().sum()}')

print(f'---------Unique---------\n{df.unique()}')