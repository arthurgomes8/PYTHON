lista=[]
for c in range(5):
    valor=int(input(f"Digite o {c+1}º valor: "))
    if len(lista)==0:
        lista.append(valor)
    else:
        for indice,cont in enumerate(lista):
            if valor <= cont:
                print(f"Adicionando o valor {valor} na posição {indice} da lista...")
                lista.insert(indice,valor)
                break
        else:
            print(f"Adicionando o valor {valor} no final da lista...")
            lista.append(valor)
print(f"{lista}")
