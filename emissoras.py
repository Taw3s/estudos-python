cont = 0
soma = 0
maior = 0
aSBT = 0
soma_g = 0
cout_g = 0
while True:
    
    idade = int ( input('Digite a idade da pessoa (Digite 0 para força-parada:'))
    if idade == 0:
                print('Programa encerrado!')
            
                break
    canal = str(input('Digite o canal de preferência(Globo/Record/SBT:'))
    if canal == 'Globo':
        soma_g = soma_g + idade
        count_g += 1 
        media_g = soma_g / count_g 
    if canal == 'SBT' and idade < 20:
        aSBT += 1
    maior = idade
    cont += 1
print('-----------------------------------------------------------------------')
print( 'A medida das pessoas que assistem globo é:' ,  media_g)
print('O mais velho tem:', maior , 'anos')
print(aSBT , 'pessoas preferem o SBT')
