reta_1=int(input("Diga o comprimento da reta 1: "))
reta_2=int(input("Diga o comprimento da reta 2: "))
reta_3=int(input("Diga o comprimento da reta 3:"))

if reta_1+reta_2>reta_3 and reta_2+reta_3>reta_1 and reta_1+reta_3>reta_2:
    print("Com essas retas é possivel fazer um triangulo")

    if reta_1 == reta_2 == reta_3:
        print("Voce vai fazer um triangulo EQUILATERO")
    elif reta_1==reta_2!=reta_3 or reta_2==reta_3!=reta_1 or reta_3==reta_1!=reta_2:
        print("Voce vai fazer um triangulo ISOCELES")
    else:
        print("Voce vai fazer um triangulo ESCALENO")

else:
    print("Com essas retas não é possivel fazer um triangulo")