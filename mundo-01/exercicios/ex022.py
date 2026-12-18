# Crie um programa que leia o nome completo de uma pessoa e mostre
# O Nome com, todas as letras maisculas
# O nome com todas minusculas
# Quantas letras no geral sem considerar espaços
# Quantas letras tem o primeiro nome

nome = input('Qual o seu nome completo? ').strip()

print(f'''
Nome: {nome}
Nome em MAIÚSCULAS: {nome.upper()}
Nome em minúsculas: {nome.lower()}
Letras no geral (sem espaços): {len(nome) - nome.count(' ')}
Letras do primeiro nome: {len(nome.split()[0])}
Split do nome: {nome.split()}
''')
