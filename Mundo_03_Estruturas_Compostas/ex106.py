def nota (*n, sit=False):
    """
    -> Funçao para fazer a nota de varios alunos.
    :param n: Notas de um aluno (varias)
    :param sit: Situaçao do aluno
    :return: dicionario informaçoes sobre a nota de um aluno.
    """


    r = dict()
    r ['total'] = len(n)
    r ['maior'] = max(n)
    r ['menor'] = min(n)
    r ['media'] = sum(n) / len(n)
    if sit:
        if r['media'] >= 7:
            r['sit'] = 'BOA'
        elif r['media'] >= 5:
            r['sit'] = 'Recuperaçao'
        else:
            r['sit'] = 'REPROVADO'
    return r

# programa principal
resp = nota(7.0, 6.6, 9.0, 7.0, 8.0, 9.0, sit=True)
print (f'o total de notas foi: {resp["total"]}')
print (f'a maior nota foi: {resp["maior"]}')
print (f'a menor nota foi: {resp["menor"]}')
print (f'a media das notas foi de: {resp["media"]:.2f}')
print (resp)






