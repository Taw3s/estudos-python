numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]   #Cria a lista 

pares = [] #Lista vazia para armazenar os números pares que forem encontrados

if numeros: #Estabeçece uma condição para verificar se a lista de números não está vazia
    for numero in numeros: #Percorre cada número da lista de números
        if numero % 2 == 0: #Se o numero for par 
            pares.append(numero) #Ira armazenar este numero na lista
print(pares) #Mostra a lista com os numeros pares