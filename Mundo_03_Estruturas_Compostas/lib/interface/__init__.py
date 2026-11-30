def leiaInt (msg):
    while True:
        try:
            num = int(input(msg))
        except (ValueError, TypeError):
            print('\033[0;31mERRO! Por favor, digite um numero válido!\033[m')
            continue
        except KeyboardInterrupt:
            print('O usuário preferiu não informar o número.')
            return 0
        else:
            return num

def linha(tam=42):
    return '-' * tam


def cabeçalho(txt):
    print(linha())
    print(txt.center(42))
    print(linha())


def menu(lista):
    cabeçalho('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'{c}. {item}')
        c += 1
    print(linha())
    opc = leiaInt('Sua opçao: ')
    return opc

