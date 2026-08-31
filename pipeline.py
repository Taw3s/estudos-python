import csv

with open('estoque.csv' , 'r' , encoding = 'UTF-8') as arq:
    leitor = csv.reader(arq, delimiter=',')
    for linha in leitor:
        print(linha)
