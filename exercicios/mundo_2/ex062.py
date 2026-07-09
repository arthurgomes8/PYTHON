primeiro_termo=int(input("Qual é o primeiro termo da Progressão Aritmética?: "))
razao=int(input("E qual é sua razão?: "))
soma=primeiro_termo+razao
contador=2
ultimo_termo=0
print(f"{primeiro_termo}",end="-> ")
while contador <=10:
    print(f"{soma}",end="-> ")
    soma+=razao
    contador+=1

contador=1
print("Acabou os 10 primeiros termos")
resposta=int(input("Você quer fazer mais quantos termos?: "))
if resposta > 0:
    while contador <= resposta:
        print(f"{soma}",end="-> ")
        soma+=razao
        contador+=1
else:
    print("Ok,até breve.")
print("FIM!")