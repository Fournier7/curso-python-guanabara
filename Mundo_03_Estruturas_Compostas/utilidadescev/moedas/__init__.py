def moedas(preco=0, simbolo='R$'):
    return f'{simbolo}{preco:.2f}'.replace('.', ',')

def aumentar(preco=0, taxa=0, formato=False):
    res = preco + (preco * taxa / 100)
    return res if formato is False else moedas(res)


def diminuir(preco=0, taxa=0, formato=False):
    res = preco - (preco * taxa / 100)
    return res if formato is False else moedas(res)


def dobro(preco=0, formato=False):
    res = preco * 2
    return res if formato is False else moedas(res)


def metade(preco=0, formato=False):
    res = preco / 2
    return res if formato is False else moedas(res)

def resumo(p=0, taxa_aum=0, taxa_red=0):
    print('-' * 30)
    print('RESUMO DO VALOR'.center(30))
    print('-' * 30)
    print(f'Preço analisado:\t{moedas(p)}')
    print(f'Dobro do preço:\t\t{dobro(p, True)}')
    print(f'Metade do preço:\t{metade(p, True)}')
    print(f'{taxa_aum}% de aumento:\t\t{aumentar(p, taxa_aum, True)}')
    print(f'{taxa_red}% de reduçao:\t\t{diminuir(p, taxa_red, True)}')
    print('-' * 30)


