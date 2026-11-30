from lib.interface import *
from lib.arquivo import *
from time import sleep
arq = 'cursoemvideo.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu (['Ver pessoas cadastradas', 'Cadastrar nova pessoa', 'Sair do sistema'])
    if resposta == 1:
        # opçao de lista o conteudo de um arquivo!
        lerArquivo(arq)
    elif resposta == 2:
        # opçao para cadastrar nova pessoa.
        cabeçalho('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = leiaInt('Idade: ')
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        cabeçalho('Saindo do sistema, ate logo!')
        break
    else:
        print('\033[0;31mERRO! Por favor, digite uma opçao valida!\033[m')
    sleep(1)
