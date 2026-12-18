# Faça uim algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento. Data:15/09/2026

salario_funcionario = float(input('Qual o salário do funcionário? R$'))
aumento_salarial = salario_funcionario + (salario_funcionario * 15 / 100)
print(f'''O salário que antes era de: R${salario_funcionario:.2f},
com um aumento de 15% passa a ser de: R${aumento_salarial:.2f}''')
