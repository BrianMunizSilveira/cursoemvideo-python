# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos Dólares ela pode comprar. Considere US$1.00 = R$ 5.12

real = float(input('Quanto dinheiro você tem na carteira? R$'))

dolar    = real / 5.12
euro     = real / 5.55
libra    = real / 6.48
iene     = real / 0.034
rublo    = real / 0.061
yuan     = real / 0.71
peso_arg = real / 0.0051
bitcoin  = real / 350000
won      = real / 0.0038
rupia    = real / 0.061
franco   = real / 5.75
canadense= real / 3.75
australiano= real / 3.35

print(f'''Com R${real:.2f} você pode comprar:
US${dolar:<12.2f} (Dólar)
€{euro:<14.2f} (Euro)
£{libra:<14.2f} (Libra Esterlina)
¥{iene:<14.2f} (Iene Japonês)
₽{rublo:<14.2f} (Rublo Russo)
¥{yuan:<14.2f} (Yuan Chinês)
${peso_arg:<14.2f} (Peso Argentino)
₿{bitcoin:<14.8f} (Bitcoin)
₩{won:<13.2f}  (Won Sul-Coreano)
₹{rupia:<14.2f} (Rupia Indiana)
CHF{franco:<12.2f} (Franco Suíço)
C${canadense:<14.2f} (Dólar Canadense)
A${australiano:<14.2f} (Dólar Australiano)
''')
