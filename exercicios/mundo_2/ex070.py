produto=""
preço=0
contador=0
barato=0
nome_barato=""
soma=0
caro=0
while True:
    print("CADASTRE UM PRODUTO")
    produto=input("Qual o nome do produto?: ")
    preço=float(input(f"Qual o preço do {produto}?:"))
    soma+=preço
    contador+=1
    if contador == 1:
        barato=preço
        nome_barato=produto
    else:
        if preço < barato:
            barato=preço
            nome_barato=produto
    if preço > 1000:
        caro+=1
    resposta=input("Quer cadastrar mais produtos? [S/N]").upper()
    if resposta == "N":
        break
    if resposta !="S":
        while resposta !="S":
            resposta=input("Quer cadastrar mais produtos? [S/N]").upper()
            if resposta == "S":
                break
print(f"O total dos valores é {soma}")
print(f"{caro} produtos custam mais de R$1000")
print(f"O produto mais barato é o {nome_barato}")
    
    