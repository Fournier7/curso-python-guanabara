import urllib.request
from urllib.error import URLError

try:
    site = urllib.request.urlopen('http://www.pudim.com')
except URLError:
    print('\033[0;31mERRO! SITE OFF\033[m')
else:
    print('Consegui acessar o site Pudim com sucesso!')
    print('O site esta online!')
