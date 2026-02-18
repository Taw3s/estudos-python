precos = [150, 89, 450, 120, 500, 30] #Cria a lista
maior_preco = 0 #Define a variavel para armazenar o maior preço encontrado, iniciando com 0
for preco in precos: #Inicia o loop para percorrer todos os itens da lista de preços
    if preco > maior_preco: #Se o preço atual for maior que o maior preço armazenado
        maior_preco = preco #Maior preço recebe o maior preço encontrado
print("O maior preço é:", maior_preco) #Print de lei