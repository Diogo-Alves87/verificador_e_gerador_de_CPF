import subprocess
import Gerador_de_cpf
import Verificador_de_cpf

while True:
    print('O que você quer fazer?')
    sistema = input('[V]erificar [G]erar um cpf:').lower()
    if sistema.startswith('g'):
        subprocess.run('cls', shell= True)
        Gerador_de_cpf.gerar_novo_cpf()
    elif sistema.startswith('v'):
        subprocess.run('cls', shell= True)
        Verificador_de_cpf.verificar_novo_cpf()