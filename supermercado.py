soma = 0
print('Bem vindo ao Caixa!')
print('--------------------------------------------------------------------')
while True:
    preço = float(input('Digite o valor do produto (Digite -1 para parar!):'))
    if preço == -1:
        break
    soma = soma + preço
print ('Total à pagar:', soma) 
                  
