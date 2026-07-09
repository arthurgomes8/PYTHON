soma=0
for contador in range(1,7):
    numeros=int(input(f"Digite o {contador}º valor: "))
    if numeros % 2==0:
        soma+=numeros
print(f"A soma dos numeros pares digitados é igual a {soma}")