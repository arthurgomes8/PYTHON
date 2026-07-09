soma=0
qtd=0
numero=int(input("Digite um numero: "))
soma=numero
qtd=1
while numero!=999:
    numero=int(input("Digite um numero: "))
    soma+=numero
    qtd+=1
print(f"A soma no total deu {soma} com {qtd} numeros digitados")