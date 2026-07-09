import pacote

format=False
preco=float(input("Digite o preço:R$"))
resposta=input("Você deseja o preço formatado? [S/N]").upper()
if resposta=="S":
    format=True
else:
    format=False
print(f"Aumentando em 10% temos {pacote.aumentar(preco,format)}")
print(f"Diminuindo em 10% temos {pacote.diminuir(preco,format)}")
print(f"O dobro de {pacote.moeda(preco,format)} é {pacote.dobro(preco,format)}")
print(f"A metade de {pacote.moeda(preco,format)} é {pacote.metade(preco,format)}")

