from random import choice
from time import sleep
opçoes=("Pedra","Papel","Tesoura")

print("Ola,vamos jogar uma partida de jokenpô.")
escolha_maquina=choice(opçoes)
escolha_jogador=int(input("Eu ja fiz minha escolha.E você?: [1]Pedra [2]Papel [3]Tesoura "))

if escolha_jogador==1 or escolha_jogador==2 or escolha_jogador==3:

    print("JO")
    sleep(1)
    print("KEN")
    sleep(1)
    print("PO!!!")

    print("-="*13)
    print(f"A maquina escolheu {escolha_maquina}")
    print(f"O jogador escolheu {opçoes[escolha_jogador-1]}")
    print("-="*13)

    if escolha_jogador==1 and escolha_maquina==opçoes[2]:
        print("Parabens,eu escolhi Tesoura e você Pedra,Voce Ganhou!")
    elif escolha_jogador==1 and escolha_maquina==opçoes[1]:
        print("Nao foi dessa vez,eu escolhi Papel e você Pedra,voce perdeu")
    elif escolha_jogador==1 and escolha_maquina==opçoes[0]:
        print("Nossa, nós empatamos!")
    elif escolha_jogador==2 and escolha_maquina==opçoes[0]:
        print("Parabens,eu escolhi Pedra e você Papel,Voce Ganhou!")
    elif escolha_jogador==2 and escolha_maquina==opçoes[2]:
        print("Nao foi dessa vez,eu escolhi Tesoura e você Papel,voce perdeu")
    elif escolha_jogador==2 and escolha_maquina==opçoes[1]:
        print("Nossa, nós empatamos!")
    elif escolha_jogador==3 and escolha_maquina==opçoes[1]:
        print("Parabens,eu escolhi Papel e você Tesoura,Voce Ganhou!")
    elif escolha_jogador==3 and escolha_maquina==opçoes[0]:
        print("Nao foi dessa vez,eu escolhi Pedra e você Tesoura,voce perdeu")
    elif escolha_jogador==3 and escolha_maquina==opçoes[2]:
        print("Nossa, nós empatamos!")
else:
    print("[ERRO]Comando Invalido")
print("Vamos jogar denovo!")

