def leiaInt (msg):
    n = input(msg).strip()
    while not n.isnumeric():
        print('\033[0;31mERRO! O programa falhou, digite novamente!\033[m')
        n = input(msg).strip()
    return int(n)


#programa principal
num = leiaInt('Digite um numero: ')
print (f'Voce digitou o numero {num}')


