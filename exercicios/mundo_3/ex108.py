import pacote


preco=float(input("Digite o preço:R$"))
print(f"Aumentando em 10% temos {pacote.aumentar(preco)}")
print(f"Diminuindo em 10% temos {pacote.diminuir(preco)}")
print(f"O dobro de {pacote.moeda(preco)} é {pacote.dobro(preco)}")
print(f"A metade de {pacote.moeda(preco)} é {pacote.metade(preco)}")

