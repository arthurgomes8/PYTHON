def aumentar(x,z,format):
    y=(x*(z/100))+x
    return moeda(y,format)

def diminuir(x,z,format):
    y=x-(x*(z/100))
    return moeda(y,format)

def dobro(x,format):
    y=x*2
    return moeda(y,format)

def metade(x,format):
    y=x/2
    return moeda(y,format)

def moeda(y,formatacao):
    if formatacao==True:
        return (f"R${y:.2f}")
    else:
        return (f"{y}")
    
def resumo(valor,aumento,diminui,formatacao):
    print("-"*30)
    print(f"{"RESUMO DO VALOR":^30}")
    print("-"*30)
    if formatacao==True:
        print(f"Preço analisado:{"R$":>10}{valor}")
        print(F"Dobro do preço: {"R$":>10}{valor*2}")
        print(F"Metade do preço: {"R$":>10}{valor/2}")
        print(f"{aumento}% de aumento:{"R$":>10}{valor+(valor*(aumento/100))}")
        print(f"{diminui}% de desconto:{"R$":>10}{valor-(valor*(diminui/100))}")
    else:
        print(f"Preço analisado:{valor:>10}")
        print(F"Dobro do preço: {valor*2:>10}")
        print(F"Metade do preço: {valor/2:>10}")
        print(f"{aumento}% de aumento:{valor+(valor*(aumento/100)):>10}")
        print(f"{diminui}% de desconto:{valor-(valor*(diminui/100)):>10}")
    print("-"*30)
