x=("Lapis",1.75,"Borracha",2.00,"Caderno",15.90,"Estojo",25.00)
y=("Transferidor",4.20,"Compasso",9.99,"Mochila",120.32,"Canetas",22.30)
tupla=x+y

print("-"*40)
print(f"{"LISTAGEM DE PREÇOS":^40}")
print("-"*40)
for c in tupla:
    if type(c)==str:
        print(f"{c:.<30}",end="")
    elif type(c)==float:
        print(f"R${c:>7}")
print("-"*40)