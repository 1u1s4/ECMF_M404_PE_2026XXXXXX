import pandas as pd

pd.read_csv()

archivo = open('problemas/input/0022_names.txt')

#nombres = [nombre.replace('"', '') for nombre in archivo.read().split('","')]

nombres = archivo.read()
nombres = nombres.split('","')

for nombre in nombres:
    print(nombre.replace('"', ''))