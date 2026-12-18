# Crie um programa que sorteie 1 número aleatório entre 1 e 60, como se fosse o primeiro número da Mega-Sena. Exiba o número sorteado.

from random import randint

numero_sorteado = randint(1, 60)
print(f'O número sorteado foi : {numero_sorteado}. ')
