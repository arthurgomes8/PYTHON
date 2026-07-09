numero=int(input("Digite um numero: "))

if numero % 2==0:
    print("\033[36mNumero Par\033[m")
else:
    print("\033[31mNumero Impar\033[m")