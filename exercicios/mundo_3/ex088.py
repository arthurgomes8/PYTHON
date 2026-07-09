from random import sample
from time import sleep
lista=[]
vezes=int(input("Quantos jogos vc vai fazer? "))
for c in range (vezes):
    numeros = sorted(sample(range(1, 61), 6))
    lista.append(numeros)
print("Abaixo esta os jogos que eu fiz para te auxiliar: ")
for indice,c in enumerate(lista):
    print(f"{indice+1} jogo: {c}")
    sleep(1)
print("BOA SORTE :D")