soma = 0
count = 0

while True:
    if count == 5:
        break
    nota = float(input('Digite a nota do aluno:'))
    soma = soma + nota
    count += 1
print ('A soma total da nota dos 5 alunos é:', soma , 'E a media aritimetica é:',
       soma/count)
    
