import Verificador_de_cpf
import random
import sys
import subprocess

def gerar_novo_cpf():
    nove_digitos = ''
    for i in range(9):
        nove_digitos += str(random.randint(0,9))
    resultado = 0
    i = 0
    for numero in nove_digitos:
        resultado +=  int(numero) * (10 - i)
        i += 1
    digito = (resultado *10) %11
    digito = digito if digito <= 9 else  0

    resultado = 0
    i = 0

    dez_digitos = nove_digitos + str(digito)
    for numero in dez_digitos:
        resultado +=  int(numero) * (11 - i)
        i += 1
    digito_2 = (resultado *10) %11
    digito_2 = digito_2 if digito_2 <= 9 else  0

    cpf_testado = nove_digitos + str(digito) + str(digito_2)
    print(cpf_testado)
