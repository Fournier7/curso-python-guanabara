def voto (anonasc):
    from datetime import date
    idade = date.today().year - anonasc
    if idade < 16:
        return f'Com {idade} anos: Voce ainda nao pode votar!'
    elif 16 <= idade < 18 or idade >= 70:
        return f'Com {idade} anos: VOTO OPCIONAL'
    else:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO'


#programa principal
nasc = int(input('Digite o ano que voce nasceu: '))
print (voto(nasc))
