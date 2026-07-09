reta_1=int(input("Diga o comprimento da reta 1: "))
reta_2=int(input("Diga o comprimento da reta 2: "))
reta_3=int(input("Diga o comprimento da reta 3:"))

if reta_1+reta_2>reta_3 and reta_2+reta_3>reta_1 and reta_1+reta_3>reta_2:
    print("Com essas retas é possivel fazer um triangulo")
else:
    print("Com essas retas não é possivel fazer um triangulo")