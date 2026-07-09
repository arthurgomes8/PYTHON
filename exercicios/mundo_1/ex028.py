import random

sortido = random.randint(1, 5)

print("Eu sou o grande CyberPC 3000 muahahahha")
tentar = input("Ninguem nunca conseguiu adivinhar um numero que eu penso, voce consegue? [S/N]: ")
if tentar.upper()== "S":
    resposta = int(input("Mero mortal, tente adivinhar o numero que eu pensei entre 1 e 5!: "))

    if resposta == sortido:
        print("IMPOSSIVEL!!! Eu nao acredito!")
        print(f"O numero que eu escolhi tambem foi o {sortido}")
        print("Voce me venceu...")

    else:
        print("Muahahaha, sigo invicto!")
        print(f"O numero que eu havia escolhido foi o {sortido}")

else:
    print("Sabia que voce nao teria coragem")
    