temporario = []

def maior(*numeros):
    maior = numeros[0]

    for numero in numeros:
        if numero > maior:
            maior = numero

    print(f"Foram informados {len(numeros)} números.")
    print(numeros)
    print(f"O maior número digitado foi {maior}")

while True:
    x = int(input("Digite um número: "))
    temporario.append(x)

    resposta = input("Quer continuar? [S/N] ").upper()
    if resposta == "N":
        break
maior(*temporario)