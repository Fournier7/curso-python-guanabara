import moedas

p = float(input('Digite o preço: '))
print (f'A metade de R${p} é {moedas.metade(p)}')
print (f'O dobro de R${p} é {moedas.dobro(p)}')
print (f'Aumentando 10%, temos: {moedas.aumentar(p, 10, True)}')
print (f'Diminuindo 13%, temos: {moedas.diminuir(p, 13, True)}')

