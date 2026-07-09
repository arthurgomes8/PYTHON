lista=[]
lista_par=[]
lista_impar=[]
while True:
    valor=(int(input("Digite um valor: ")))
    lista.append(valor)
    if valor % 2 == 0:
        lista_par.append(valor)
    else:
        lista_impar.append(valor)
    resposta=input("Quer adicionar mais? [S/N]").strip().upper()
    if resposta == "N":
        break
print(f"Lista completa: {lista}")
print(f"Lista dos Pares: {lista_par}")
print(f"Lista dos Impares: {lista_impar}")