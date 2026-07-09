distancia=float(input("Qual a distancia do seu destino?"))

if distancia<=200.0:
    calculo=distancia*0.50
    print(f"O custo é de {calculo} R$")
else:
    calculo=distancia*0.45
    print(f"O custo é de {calculo} R$")
print("Boa viagem!")