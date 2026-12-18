'''
from math import (
    # Constantes
    pi, e, tau, inf, nan,
    # Raízes e Potências
    sqrt, pow, exp, expm1,
    # Arredondamento
    ceil, floor, trunc,
    # Valor absoluto e sinal
    fabs, copysign,
    # Fatorial, GCD, LCM
    factorial, gcd, lcm,
    # Logaritmos
    log, log2, log10, log1p,
    # Trigonometria
    sin, cos, tan,
    # Trigonometria inversa
    asin, acos, atan,
    # Conversões
    degrees, radians,
    # Hiperbólicas
    sinh, cosh, tanh,
    # Verificações
    isnan, isinf, isfinite, isclose,
    # Somatórios
    fsum, prod,
    # Resto e divisão
    fmod, modf, frexp, ldexp,
    # Combinações
    comb, perm, atan2,
)

# ---------- Entrada de dados ----------
num = float(input('Digite um número real: '))
inteiro = int(input('Digite um número inteiro positivo: '))

print('\n' + '=' * 60)
print('LABORATÓRIO MATEMÁTICO'.center(60))

# ---------- 1. Constantes ----------
print('\n📌 1. CONSTANTES MATEMÁTICAS')
print(f'pi = {pi}')
print(f'e  = {e}')

print(f'tau = {tau}')
print(f'inf = {inf}')
print(f'nan = {nan}')

# ---------- 2. Raízes e Potências ----------
print('\n📌 2. RAÍZES E POTÊNCIAS')
print(f'sqrt({num})        = {sqrt(abs(num)):.4f}')
print(f'pow({num}, 2)      = {pow(num, 2):.4f}')
print(f'exp({num})         = {exp(num):.4f}')
print(f'expm1({num})       = {expm1(num):.4f}')

# ---------- 3. Arredondamentos ----------
print('\n📌 3. ARREDONDAMENTOS E TRUNCAMENTO')
print(f'ceil({num})        = {ceil(num)}')
print(f'floor({num})       = {floor(num)}')
print(f'trunc({num})       = {trunc(num)}')

# ---------- 4. Fatorial, GCD e LCM ----------
print('\n📌 4. VALOR ABSOLUTE, GCD E LCM')
print(f'factorial({inteiro}) = {factorial(inteiro)}')
print(f'gcd({inteiro}, 12)  = {gcd(inteiro, 12)}')
print(f'lcm({inteiro}, 12    = {lcm(inteiro, 12)})')

# ---------- 6. Logaritmos ----------
print('\n📌 6. LOGARITMOS E EXPONENCIAIS')
print(f'log({abs(num)})     = {log(abs(num)):.4f}')
print(f'log2({abs(num)})    = {log2(abs(num)):.4f}')
print(f'log10({abs(num)})   = {log10(abs(num)):.4f}')
print(f'log1p({num})        = {log1p(num):.4f}')

# ---------- 7. Trigonometria ----------
ang = radians(num) # converte para radianos
print('\n📌 7. TRIGONOMETRIA (ângulo em radianos)')
print(f'sin({ang:.4f})      = {sin(ang):.4f}')
print(f'cos({ang:.4f})      = {cos(ang):.4f}')
print(f'tan({ang:.4f})      = {tan(ang):.4f}')

# ---------- 8. Trigonometria inversa ----------
valor_valido = max(-1.0, min(1.0, num / 10)) # garante intervalo [-1, 1]
print('\n📌 8. TRIGONOMETRIA INVERSA')
print(f'asin({valor_valido:.4f}) = {asin(valor_valido):.4f}')
print(f'acos({valor_valido:.4f}) = {acos(valor_valido):.4f}')
print(f'atan({num})              = {atan(num):.4f}')
print(f'atan2({num}, 2)          = {atan2(num, 2):.4f}')

# ---------- 9. Conversões ----------
print('\n📌 9. CONVERSÕES DE ÂNGULO')
print(f'degrees({num}) = {degrees(num):.4f}')
print(f'radians({num}) = {radians(num):.4f}')

# ---------- 10. Hiperbólicas ----------
print('\n📌 10. FUNÇÕES HIPERBÓLICAS')
print(f'sinh({num}) = {sinh(num):.4f}')
print(f'cosh({num}) = {cosh(num):.4f}')
print(f'tanh({num}) = {tanh(num):.4f}')

# ---------- 11. Verificações ----------
print('\n📌 11. VERIFICAÇÕES')
print(f'isnan({num})     = {isnan(num)}')
print(f'isinf({num})     = {isinf(num)}')
print(f'isfinite({num})  = {isfinite(num)}')
print(f'isclose({num}, {num}) = {isclose(num, num)}')

# ---------- 12. Somatórios ----------
print('\n📌 12. SOMATÓRIOS E PRODUTOS')
print(f'fsum([1, 2, 3, {num}]) = {fsum([1, 2, 3, num]):.4f}')
print(f'prod([1, 2, 3, 4])      = {prod([1, 2, 3, 4])}')

# ---------- 13. Resto e divisão ----------
print('\n📌 13. RESTO E DIVISÃO')
print(f'fmod({num}, 3)   = {fmod(num, 3):.4f}')
parte_frac, parte_int = modf(num)
print(f'modf({num})      = parte fracionária {parte_frac:.4f}, parte inteira {parte_int:.4f}')
mantissa, expoente = frexp(num)
print(f'frexp({num})     = mantissa {mantissa:.4f}, expoente {expoente}')
print(f'ldexp(1.5, 3)    = {ldexp(1.5, 3):.4f}')

# ---------- 14. Combinações e permutações ----------
print('\n📌 14. COMBINAÇÕES E PERMUTAÇÕES')
print(f'comb({inteiro}, 2) = {comb(inteiro, 2)}')
print(f'perm({inteiro}, 2) = {perm(inteiro, 2)}')

print('\n' + '=' * 60)
print('FIM DO LABORATÓRIO'.center(60))
print('=' * 60)

'''

'''
from datetime import datetime, date, time, timedelta

# ---------- Data e hora atuais ----------
agora = datetime.now()
print(f'Agora: {agora}')
print(f'Ano: {agora.year}, Mês: {agora.month}, Dia: {agora.day}')
print(f'Hora: {agora.hour}:{agora.minute}:{agora.second}')

# ---------- Criando datas manualmente ----------
nascimento = datetime(1970, 6, 7)
print(f'Nascimento: {nascimento}')

# ---------- Diferença entre datas ----------
idade = agora - nascimento
print(f'Dias de vida: {idade.days}')
print(f'Anos aproximados: {idade.days // 365}')

# ---------- Somando/subtraindo tempo ----------
daqui_7_dias = agora + timedelta(days=7)
ha_2_horas = agora - timedelta(hours=2)
print(f'Daqui a 7 dias: {daqui_7_dias}')
print(f'Há 2 horas: {ha_2_horas}')

# ---------- Formatação (strftime) ----------
print(f'Formatado: {agora.strftime("%d/%m/%Y %H:%M:%S")}')
print(f'Dia da semana: {agora.strftime("%A")}')
print(f'Mês por extenso: {agora.strftime("%B")}')

# ---------- Convertendo string → data (strptime) ----------
data_texto = '25/12/2025'
data_conv = datetime.strptime(data_texto, '%d/%m/%Y')
print(f'Convertido: {data_conv}')
print(f'Faltam {(data_conv - agora).days} dias para o Natal')
'''

import os

# ---------- Diretório atual ----------
print(f'Diretório atual: {os.getcwd()}')

# ---------- Listar arquivos ----------
print('\nArquivos no diretório atual:')
for item in os.listdir('.'):
    tipo = '📁' if os.path.isdir(item) else '📄'
    tamanho = os.path.getsize(item) if os.path.isfile(item) else 0
    print(f'  {tipo} {item} ({tamanho} bytes)')

# ---------- Informações do sistema ----------
print(f'\nSistema: {os.name}')
print(f'CPUs: {os.cpu_count()}')
print(f'Usuário: {os.getlogin()}')
print(f'Separador de caminho: "{os.sep}"')

# ---------- Variáveis de ambiente ----------
print(f'\nHOME: {os.getenv("HOME")}')
print(f'PATH tem {len(os.environ.get("PATH", "").split(os.pathsep))} entradas')

# ---------- Juntando caminhos (multiplataforma) ----------
pasta = 'documentos'
arquivo = 'relatorio.txt'
caminho = os.path.join(pasta, arquivo)
print(f'\nCaminho montado: {caminho}')

# ---------- Verificações ----------
print(f'\nExiste? {os.path.exists(caminho)}')
print(f'É arquivo? {os.path.isfile(caminho)}')
print(f'É pasta? {os.path.isdir(caminho)}')