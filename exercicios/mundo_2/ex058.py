import random
sortido=random.randint(1,10)

escolhido=0
palpite=1
print("Eu o grande CyberPC 3000 estou de volta muahaha")
print("Dessa vez mais piedoso,vou deixar voce jogar ate acertar")
while escolhido!=sortido:
    escolhido=int(input("Pois bem mortal,escolha um numero entre 1 e 10: "))
    if escolhido!=sortido:
        palpite+=1
print(f"Muito bem você acertou o meu numero sorteado ({sortido}) em {palpite} palpites")