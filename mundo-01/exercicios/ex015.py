# Exercício Python 15: Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.

dias_alugados = int(input('Quantos dias alugados? '))
km_rodados = float(input('Quantos Km rodados? '))

aluguel_carro = dias_alugados * 60
aluguel_km = km_rodados * 0.15
total_a_pagar = aluguel_carro + aluguel_km

print(f'O total a pagar é: R${total_a_pagar:.2f}')
