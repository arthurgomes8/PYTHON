#MINHA RESOLUÇÃO#

# print("\033[7m-="*13)
# print("Verificador de PALINDROMOS")
# print("-="*13,end="")
# print("\033[m")


# frase=input("Digite uma frase: ").strip()
# lista=frase.split()
# junção="".join(lista)
# junção_invertida=junção[::-1]
# print(f"O inverso de {frase.upper()} é {junção_invertida.upper()}")
# if junção_invertida.upper()==frase.upper():
#     print("\033[32mEssa frase é um PALINDROMO!\033[m")
# else:
#     print("\033[31mEssa frase não é um palindromo\033[m")

#RESOLUÇÂO GUANABARA#

frase=input("Digite uma frase: ").strip().upper()
lista=frase.split()
junção="".join(lista)
inverso=""
for letras in range(len(junção)-1,-1,-1):
    inverso+=junção[letras]
if inverso == junção:
    print("Temos um PALINDROMO")
else:
    print("A frase digitada não é um palindromo")