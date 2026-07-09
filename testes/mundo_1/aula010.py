# digito = input("Digite um numero: ")

# if digito.isdigit():
#     print("Número válido")
# else:
#     print("Isso não é um número")

# fome = False
# if not fome:
#     print("Está satisfeito")
# else:
#     print("Esta com fome")

n1=float(input("Digite sua primeira nota: "))
n2=float(input("Digite sua segunda nota: "))
media=(n1+n2)/2

print(f"A sua media é : {media:.2f}")
print(f"Parabens" if media>=5 else "Estude mais!")