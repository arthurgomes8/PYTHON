import pacote

format=False
preco=float(input("Digite o preço:R$"))
aumento=float(input("Em quanto vc quer aumentar? "))
diminuir=float(input("Em quanto você quer diminiur? "))
resposta=input("Você deseja o preço formatado? [S/N]").upper()
if resposta=="S":
    format=True
else:
    format=False
pacote.resumo(preco,aumento,diminuir,format)

