
def verificar_novo_cpf():
    import re
    a = True
    while a:
        cpf = input('Digite o seu cpf:')
    # cpf_formado = cpf.replace('.', '').replace('-', '').replace(',','').replace(' ','')
        cpf_formado = re.sub(r'[^0-9]','',cpf)

        if cpf_formado == cpf_formado[0] * len(cpf_formado):
           print('Por gentileza digite um número válido')
           continue

        resultado = 0
        i = 0

        nove_digitos = cpf_formado[:9]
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
        if cpf_formado == cpf_testado:
            print(f'o cpf:{cpf} é válido')
            a = False
        else:
            print('cpf inválido')
            a = False
    
        
