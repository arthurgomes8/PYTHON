import random
from time import sleep
contVitoria=0
contEmpate=0
soma=0
while True:
    soma=0
    EscolhaMaquina=random.choice(("PAR","IMPAR"))
    NumeroMaquina=random.randint(1,10)
    print("Vamos jogar par ou impar!")
    EscolhaJogador=input("Você escolhe Par ou Impar? ").upper()
    NumeroJogador=int(input("Você escolhe qual numero(entre 1 e 10)? "))
    soma=NumeroJogador+NumeroMaquina
    print("Ok,no 3 vamos mostrar os nossos numeros escolhidos beleza?")
    print("1...")
    sleep(1)
    print("2...")
    sleep(1)
    print("3!!!")
    print(f"Eu escolhi {NumeroMaquina} e você {NumeroJogador}")
    print(f"A soma foi igual a {soma}")
    if soma % 2==0:
        if EscolhaMaquina=="PAR" and EscolhaJogador=="IMPAR":
            break
        elif EscolhaMaquina=="IMPAR" and EscolhaJogador=="PAR":
            print("Eu havia escolhido Impar!")
            print("Você ganhou!")
            contVitoria+=1
            print("Vamos de novo!")
        else:
            print("Nós empatamos,vamos de novo!") 
            contEmpate+=1
    else:
        if EscolhaMaquina=="IMPAR" and EscolhaJogador=="PAR":
            break
        elif EscolhaMaquina=="PAR" and EscolhaJogador=="IMPAR":
            print("Eu havia escolhido Par!")
            print("Você ganhou!")
            contVitoria+=1
            print("Vamos de novo!")
        else:
            print("Nós empatamos,vamos de novo!") 
            contEmpate+=1
print("YOU LOSE!")
print("Foi muito divertido jogar com você")
print(f"Na nossa jogatina você ganhou \033[32m{contVitoria}\033[m vezes, e nós empatamos \033[33m{contEmpate}\033[m vezes")