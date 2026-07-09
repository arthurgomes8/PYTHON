principal=[]
temp=[]
maior=menor=0
while True:
    temp.append(input("Nome: "))
    temp.append(input("Peso: "))
    if len(principal)==0:
        maior=menor=temp[1]
    else:
        if temp[1]>maior:
            maior=temp[1]
        elif menor>temp[1]:
            menor=temp[1]
    principal.append(temp[:])
    temp.clear()
    resposta=input("Quer continuar? [S/N]").upper()
    if resposta=="N":
        break

print(f"O total de pessoas cadastradas foi {len(principal)}")
print(f"O maior peso foi de {maior}KGs.Das pessoas ",end="")
for peso in principal:
   if peso[1]==maior:
       print(peso[0],end=" ")
print(f"\nO menor peso foi de {menor}KGs.Das pessoas ",end="")
for peso in principal:
   if peso[1]==menor:
       print(peso[0],end=" ")
