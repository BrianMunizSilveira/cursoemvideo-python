# Objetivo: Escreva um programa que leia um valor em metros e o exiba convertido para centimetros e milimetros
medida = float(input('Uma distância em metros: '))
print(f'''
A medida de {medida}m corresponde a
{medida / 1000} km
{medida / 100} hm
{medida / 10} dam
{medida * 10} dm
{medida * 100} cm
{medida * 1000} mm
''')

# Resultado esperado: Uma distância em metros: 3
# 0.003 km
# 0.03 hm
# 0.3 dam
# 30 dm
# 300 cm
# 3000 mm
