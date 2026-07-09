lista=[]
for c in range(0,5):
    valor=(int(input(f"Digite um valor para a posição {c}: ")))
    lista.append(valor)

maior=max(lista)
menor=min(lista)

print(f"Essa é a lista {lista}")
print(f"O maior valor {maior} esta nas posições ",end="")
for pos,valor in enumerate(lista):
    if valor == maior:
        print(pos,end="...")
print(f"\nO menor valor {menor} esta nas posições ",end="")
for pos,valor in enumerate(lista):
    if valor == menor:
        print(pos,end="...")