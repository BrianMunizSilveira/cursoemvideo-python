preco = float(input('Qual é o valor do produto? R$'))
novo = preco - (preco * 5 / 100)
print(f'''O produto que antes custava R${preco:.2f}
com 5% de Desconto passa a custar R${novo:.2f}''')
