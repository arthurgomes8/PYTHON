altura=float(input("Qual a sua altura: "))
peso=float(input("Qual seu peso: "))
imc=peso/(altura**2)
print(f"Seu IMC é igual a {imc:.2f}")
if imc <=18.5:
    print("Abaixo do peso")
elif imc<=25:
    print("Peso ideal")
elif imc<=30:
    print("Sobrepeso")
elif imc<=40:
    print("Obeso")
elif imc>40:
    print("Obesidade Morbida")