lista=[[],[]]
for c in range(6):
    valor=int(input(f"Digite o {c}º valor: "))
    if valor%2==0:
        lista[0].append(valor)
    else:
        lista[1].append(valor)
print(f"Os pares em ordem {sorted(lista[0])}")
print(f"Os impares em ordem {sorted(lista[1])}")