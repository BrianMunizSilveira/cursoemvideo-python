from random import choice

aluno1 = str(input('1° Aluna(o): '))
aluno2 = str(input('2° Aluna(o): '))
aluno3 = str(input('3° Aluna(o): '))
aluno4 = str(input('4° Aluna(o): '))
lista = [aluno1, aluno2, aluno3, aluno4]

escolhido = choice(lista)

print(f'A/O aluna(o) escolhida/o foi {escolhido}. ')
