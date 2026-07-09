primeiro_termo=int(input("Qual é o primeiro termo da Progressão Aritmética?: "))
razao=int(input("E qual é sua razão?: "))
soma=primeiro_termo+razao
contador=2
print(f"{primeiro_termo}",end="-> ")
while contador <=10:
    print(f"{soma}",end="-> ")
    soma+=razao
    contador+=1
print("Acabou")