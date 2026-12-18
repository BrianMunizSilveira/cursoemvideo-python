#n = int(input('Digite um valor: ')) # Pede um valor -> Converte para um valor de int ao invdes de str
# n2 = n1 - 1 # Adiciona mais um ao valor digitado pelo usuário
# n3 = n1 + 1 # Substrai um ao valor digitado pelo usuário
# noinspection string-format
# print(f'Analisando o valor de {n1}, seu antecessor é {n2} e o sucessor é {n3}'.format(n1, n2, n3))
# Primeira tentativa digitei errado e coloquei "m3" ao invés de "n3"
# Segunda tentativa: Troquei antecessor por sucessor
# Analisando o valor n1, seu antecessor é n2 e o sucessor é n3
# Criando uma versão melhor abaixo ▼

# Solicita um número ao usuário
numero = int(input('Digite um valor: '))

# Exibe o resultado
print(f'''
Valor analisado: {numero}
Antecessor: {numero-1}
Sucessor: {numero+1}
''')
