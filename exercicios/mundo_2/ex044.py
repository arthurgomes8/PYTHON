preco=float(input("Quanto custa o produto?: "))
metodo=int(input("Vai pagar como?: [1]A vista [2]A vista cartão [3]Em 2 vezes [4]Em 3x ou mais"))

if metodo==1:
    calculo=preco-(preco*10/100)
    print(f"Ok,com o desconto de 10% você vai pagar {calculo}R$")
elif metodo==2:
    calculo=preco-(preco*5/100)
    print(f"Ok,com o desconto de 5% você vai pagar {calculo}R$")
elif metodo==3:
    calculo=preco/2
    print(f"Ok,pagando em 2 vezes fica 2 parcelas de {calculo}R$")
elif metodo==4:
    prestações=int(input("Ok,em quantas vezes quer pagar?"))
    calculo=preco/prestações
    print(f"Ok,em {prestações} você vai pagar {calculo}R$ mensalmente.")
else:
    print("[ERRO] Numero Invalido")