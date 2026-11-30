def ficha (jogador='Desconhecido', gol=0):
    print (f'o jogador {jogador} fez {gol} gol(s) no campeonato.')

#programa principal
nome = input('Nome do jogador: ').strip()
gols = input('Quantos Gols ele fez?: ').strip()

if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0
if nome == '':
    ficha(gol=gols)
else:
    ficha(nome, gols)

