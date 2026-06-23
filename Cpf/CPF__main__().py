import os
import Gerador_de_cpf
import Verificador_de_cpf
while True:
    print('O que você quer fazer?')
    sistema = input('[V]erificar [G]erar um cpf:').lower()
    if sistema.startswith('g'):
        os.system('cls')
        Gerador_de_cpf.gerar_novo_cpf()
    elif sistema.startswith('v'):
        os.system('cls')
        Verificador_de_cpf.verificar_novo_cpf()