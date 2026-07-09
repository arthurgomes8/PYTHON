numero=int(input("Digite um numero inteiro: "))
print("Você quer convertelo para qual base?")
resposta=input("[1] para binario [2] para octal [3] paa hexadecimal: ")

if resposta == "1":
    print(f"O numero {numero} em binario é: {bin(numero)[2:]}")
elif resposta == "2":
    print(f"O numero {numero} em octal é: {oct(numero)[2:]}")
elif resposta == "3":
    print(f"O numero {numero} em hexadecimal é: {hex(numero)[2:]}")
else:
    print("[ERRO]Comando Invalido")