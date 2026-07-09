lista=[]
while True:
    lista.append(int(input("Digite um valor: ")))
    resposta=input("Quer adicionar mais? [S/N]").strip().upper()
    if resposta == "N":
        break
print(lista)
print(f"A lista tem {len(lista)} elementos")
lista.sort(reverse=True)
print(f"A lista de forma decrescente {lista}")
for n in lista:
    if n == 5:
        print(f"A lista tambem tem o numero 5!")
        break
else:
    print("A lista nao tem o numero 5")

