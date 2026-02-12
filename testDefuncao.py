salario = float(input('Digite o salário da pessoa: '))
funcionario = input('É funcionário público? (SIM/NÃO): ').upper()
emprestimo = float(input('Digite o valor da parcela: '))

limite_percentual = 0.30 

if salario > 10000:
    limite_percentual = 0.40 
elif funcionario == 'SIM':
    limite_percentual = 0.35

valor_maximo = salario * limite_percentual

if emprestimo <= valor_maximo:
    print(f"Empréstimo APROVADO! (Seu limite era R$ {valor_maximo:.2f})")
else:
    print(f"Empréstimo NEGADO. O valor ultrapassa seu limite de {int(limite_percentual*100)}%")
