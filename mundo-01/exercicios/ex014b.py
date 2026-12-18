# Praticando conversões de temperaturas com python
C = float(input('Qual a temperatura em °C: '))

F = (9 * C) / 5 + 32
K = C + 273,15
Ra = (C + 273.15) * 9 / 5
Re = C * 4 / 5

print(f'''
Convertendo...
{C}Celsius° equivale á {F}Fahrenheit°
{C}Celsius° equivale á {K}Kelvin
{C}Celsius°equivale á {Ra}Rankine
{C}Celsius°equivale á {Re}Réaumur
''')
