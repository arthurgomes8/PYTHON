def voto(ano_nascimento):
    from datetime import date
    data=date.today().year
    idade=data-ano_nascimento
    if idade>16 and idade<18:
        return (f"Com {idade} anos: Voto Opcional")
    elif idade>=18 and idade<=60:
        return(f"Com {idade} anos: Voto Obrigatorio")
    else:
        return(f"Com {idade} anos: Não há necessidade de voto")

x=int(input("Em que ano você nasceu? "))
print(voto(x))