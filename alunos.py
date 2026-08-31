notas = [7.5, 8.0, 6.0, 9.5]    #Criamos a lista de notas, que é uma coleção de valores numéricos.

soma = 0    #Uma variavel para armazenar a soma das notas, iniciada em zero.
cont = 0    #Uma variavel para contar quantas notas existem, iniciada em zero.
for nota in notas:  #Percorre cada item da lista , um por um , como se fosse um "Para cada nota dentro da lista notas"
    
    soma = soma + nota 
    
    cont = cont + 1
    
media = soma / cont 

         
print('Somando todos os valores da o segundo resultado:', soma)

print('Existem', cont, 'notas na lista')

print('A média das notas é:', media)

if media >= 7.0:
    print('Aluno APROVADO')

else:   #Se a média não for maior ou igual a 7.0, só resta o caso de ser menor
    print('Aluno REPROVADO')