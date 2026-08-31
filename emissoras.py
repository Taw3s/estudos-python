#Pesquisa de audiência: lê idade e canal preferido de várias pessoas,
#até alguém digitar 0 como idade.

cont = 0        #Quantas pessoas responderam a pesquisa
maior = 0       #Idade da pessoa mais velha encontrada até agora
aSBT = 0        #Quantas pessoas com menos de 20 anos preferem o SBT
soma_g = 0      #Soma das idades de quem prefere a Globo
count_g = 0     #Quantas pessoas preferem a Globo
media_g = 0     #Média de idade de quem prefere a Globo (fica 0 se ninguém escolher)

while True:

    idade = int(input('Digite a idade da pessoa (Digite 0 para forçar a parada): '))
    if idade == 0:
        print('Programa encerrado!')
        break

    canal = str(input('Digite o canal de preferência (Globo/Record/SBT): '))

    if canal == 'Globo':
        soma_g = soma_g + idade
        count_g += 1
        media_g = soma_g / count_g

    if canal == 'SBT' and idade < 20:
        aSBT += 1

    #Só troca o 'maior' se a idade atual for realmente maior que a guardada.
    #Sem esse if, a variável guardaria sempre a ÚLTIMA idade digitada, não a maior.
    if idade > maior:
        maior = idade

    cont += 1

print('-----------------------------------------------------------------------')
print('Foram entrevistadas', cont, 'pessoas')
print('A média de idade das pessoas que assistem Globo é:', media_g)
print('O mais velho tem:', maior, 'anos')
print(aSBT, 'pessoas com menos de 20 anos preferem o SBT')
