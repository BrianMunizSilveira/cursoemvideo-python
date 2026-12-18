# Agora sorteie 6 números diferentes entre 1 e 60 para simular um jogo da Mega-Sena. Exiba os 6 números sorteados.

from random import sample, randint

numeros = list(range(1, 61))
sorteados = sample(numeros, 6)
print(f'Números sorteados: {sorteados}')
