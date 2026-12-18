from random import shuffle

aluno_um = str(input('Primeiro Aluno: '))
aluno_dois = str(input('Segundo Aluno: '))
aluno_tres = str(input('Terceiro Aluno: '))
aluno_quatro = str(input('Quarto Aluno: '))

lista = [aluno_um, aluno_dois, aluno_tres, aluno_quatro]
shuffle(lista)

print('A ordem de apresentação será ')
print(lista)