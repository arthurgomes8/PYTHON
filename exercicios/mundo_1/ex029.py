print("-----DETRAN-----")
velocidade=int(input("Qual a velocidade que seu carro estava?: "))

if velocidade>80:

    diferenca=velocidade-80
    calculo=diferenca*7
    print("Você foi multado")
    print(f"O valor a pagar é {calculo}R$")

else:
    print("Tudo legal,pode ficar tranquilo.")