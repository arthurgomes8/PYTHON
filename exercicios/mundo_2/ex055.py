menor_peso=0
maior_peso=0
nome_gordo=""
nome_magro=""
for contador in range (1,6):
    nome=input("Qual seu nome?: ")
    peso=int(input("Quanto vc pesa?: "))
    if contador==1:
        maior_peso=peso
        menor_peso=peso
    else:
        if peso > maior_peso:
            maior_peso=peso
            nome_gordo=nome
        if peso < menor_peso:
            menor_peso=peso
            nome_magro=nome
print("Acabou a medição")
print(f"O mais pesado foi o {nome_gordo} com {maior_peso}kgs.")
print(f"O mais leve foi o {nome_magro} com {menor_peso}kgs.")