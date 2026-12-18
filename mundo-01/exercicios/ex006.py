# Objetivo: Digite um numero: 85 /n O dobro de 85 vale 170 /n O triplo de 85 vale 255 /n A raiz quadrada de 85 é igual a 9.22
numero_do_usuario = int(input('Digite um número: '))
print(f'''
{"-" * 40}
Valor analisado: {numero_do_usuario}
O dobro de {numero_do_usuario} vale {numero_do_usuario*2}
O triplo de {numero_do_usuario} vale {numero_do_usuario*3}
A raiz quadrada de {numero_do_usuario} vale {numero_do_usuario**(1/2):.2f}
{"-" * 40}
''')