qtd50=qtd20=qtd10=qtd1=0
print(f"{"Banco Master":-^20}")
valor=int(input("Qual valor desejado para saque? "))
while True:
    while valor != 0:
        if valor % 50 == 0:
            qtd50+=1
            valor-=50
        elif valor % 20 == 0:
            qtd20+=1
            valor-=20
        elif valor % 10 == 0:
            qtd10+=1
            valor-=10
        elif valor % 1 == 0:
            qtd1+=1
            valor-=1
        if valor == 0:
            break
    break
if qtd50>=1:
    print(f"{qtd50} notas de 50")
if qtd20>=1:
    print(f"{qtd20} notas de 20")
if qtd10>=1:
    print(f"{qtd10} notas de 10")
if qtd1>=1:
    print(f"{qtd1} notas de 1")
print("Volte sempre ao Banco Master!")

    
