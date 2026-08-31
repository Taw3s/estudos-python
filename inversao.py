#Aprendendo como inverter listas

#1 - Slicing

supers = ['machado', 'gabriel', 'rian', 'matheux', 'luiz']
inverso = supers[::-1] #O slicing é uma técnica de fatiamento de listas em Python. O [::-1] , este comando faz o python percorrer a lista de trás pra frente
print(inverso)

#2 - Reverse

supers = ['machado', 'gabriel', 'rian', 'matheux', 'luiz']
supers.reverse() #Diferente do anterior , o 'reverse()' não cria uma cópia da lista original e sim inverte a própria lista original
print(supers)

#3 - Loop manual

#Este é o metodo mais complicado , pois querendo ou não é o jeito 'raiz'

supers = ['machado', 'gabriel', 'rian', 'matheux', 'luiz']
inverso = [] #Lista vazia para armazenar os itens da lista original em ordem inversa
for i in range(len(supers)-1, -1, -1): #O 'range()' é uma função que gera uma sequência de números. Neste caso, ele começa do último índice da lista (len(supers)-1) e vai até o primeiro índice (0), decrementando de 1 em 1 (-1)
    inverso.append(supers[i]) #Adiciona o ITEM da posição i. Sem o [i] seria adicionada a lista inteira a cada volta

print(inverso)

#Exercicio

linguagens = ["Python", "JavaScript", "SQL", "C#", "Java"]
inverso = []
for i in range(len(linguagens)-1, -1, -1):
    inverso.append(linguagens[i])
print(inverso)
