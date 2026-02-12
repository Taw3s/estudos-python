print ('hello')

'''Como usar o >F< String ?:

Ex:

nome = 'Maria'
print('Ola' , nome , '!')
 
 você faz desta maneira:    #Estas 3 aspas sao usadas como algo para fazer o python não ler
                             o que esta dentro dele
 
print(f'Ola , {nome}!')'''

cont = 0  #Temos que ter um contador agora , pois vamos somar 3 numeros
soma = 0  #A variavel 'Soma' é apenas para guardar números que o usuario digita

while cont < 3:  #ENQUANTO o contador nao marca 3 (O limite no caso) contara ate 3 vzs
    numeros = int(input('Digite 3 numeros:'))  #Temos que criar uma variavel para digitar
    soma = soma + numeros  #Soma recebe o numero , e soma o proximo numero em seguida
    cont = cont + 1  #O contador recebe 1 resposta e arquiva a mesma
print ('A soma de todos os seus numeros é:', soma)


# Este é o resultado , bem simples não?

#COMO USAR BREAK? (E BOOLEANO)

#Ex:

cont = 0
soma = 0
while True:
    if cont == 3:
        break
    num = int(input('Digite o numero:'))
    soma += num
    cont += num

print (soma)

#Basiquin tlgd , c usa as mesmas coisa que o de cima soq de uma forma diferente

# => COMO USAR O FOR ? COMOQ TU N SABE DESSA PAI KKK

n = 1
while n<6:
    print(n)
    n += 1

#COMO QUE EU FAÇO A MESMA COISA COM O FOR?

for n in range(0,6,1):                            #Para cada 'n' dentro , o range(start,stop,step)
    print(n + 1)                                  #O 'Stop' nunca aparece , é o pre-set de quando parar
                                                  #O 'Stard' é o número inicial
                                                  #O 'Step' é quantos vão somar 
