numero=int(input("Digite um numero para eu calcular o seu fatorial: "))
contador=1
fatorial=numero
print(f"Calculando {numero}!= {numero}",end=" ")
while numero!=contador:
    print(f"*{numero-1}", end=" ")
    numero-=1
    fatorial*=numero
print(f"= O resultado do fatorial é {fatorial}")