estoque = {
    "Painel": 650.0,
    "Inversor": 1100.0,
    "Cabo": 5.83
}

print('--BEM VINDO! PRODUTOS: Painel, Inversor ou Cabo--')

produto = input('Digite o produto que deseja: ')

if produto in estoque:
    print(f'O preço do {produto} é: R$ {estoque[produto]}')
else:
    print('Produto não encontrado no estoque.')