lista=[]
while True:
    valor=(int(input("Digite um valor: ")))
    if valor in lista:
        print("Valor duplicado,não sera adicionado")
    else:
        lista.append(valor)
        print("Valor Adicionado")
    resposta=input("Quer continuar? [S/N]").upper()
    if resposta == "N":
        break
print(f"Sua lista digitada em ordem crescente é {sorted(lista)}")