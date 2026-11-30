def leiaInt (msg):
    while True:
        try:
            num = int(input(msg))
        except ValueError, TypeError:
            print('\033[0;31mERRO! Por favor, digite um numero válido!\033[m')
            continue
        except KeyboardInterrupt:
            print('O usuário preferiu não informar o número.')
            return 0
        else:
            return num


def leiaFloat(msg):
    while True:
        try:
            num = float(input(msg))
        except ValueError:
            print('\033[0;31mERRO! Por favor, digite um numero válido!\033[m')
        except KeyboardInterrupt:
            print('O usuário preferiu não informar o número.')
            return 0
        else:
            return num


#Programa principal
num = leiaInt('Digite um Inteiro: ')
real = leiaFloat('Digite um Real: ')
print (f'Seu numero inteiro foi: {num} e o real foi: {real}')
