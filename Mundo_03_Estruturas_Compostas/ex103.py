def fatorial(n, show=False):
    """
    -> Calcula o Fatorial
    :param n: O numero calculado
    :param show: (Opicional)
    :return: O valor do fatorial de um numero n.
    """

    f = 1
    for c in range(n, 0, -1):
        if show:
            if c > 1:
                print(f'{c} x', end=' ')
            else:
                print(f'{c} =', end=' ')
        f *= c
    return f


#Programa principal
print(fatorial(5, show=True))
print(fatorial(5))
