n=0
contador=1
while True:
    contador=1 #Tem que zerar a variavel contador a cada loop
    n=int(input("Qual numero vc quer ver a tabuada (Valor negativo sai do programa): "))
    if n < 0:
        break
    print("-"*20)
    while contador<=10:
        print(f"{n} * {contador} = {n*contador}")
        contador+=1
    print("-"*20)
print("FIM!")