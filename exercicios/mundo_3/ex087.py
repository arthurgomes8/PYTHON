matriz=[[],[],[]]
tot_par=0
tot_third=0
maior_segunda=0
for l in range (3):
    for c in range (3):
        valor=int(input(f"Digite o valor de {l,c}: "))
        if valor%2==0:
            tot_par+=valor
        if l==0:
            matriz[0].append(valor)
        elif l==1:
            matriz[1].append(valor)
            if valor > maior_segunda:
                maior_segunda=valor
        elif l==2:
            matriz[2].append(valor)
    tot_third+=valor
for l in range(3):
    for c in range(3):
        print(f"{matriz[l][c]:^5}",end="")
    print()
print(f"A soma dos pares é {tot_par}")
print(f"A soma dos valores da terceira coluna é {tot_third}")
print(f"O maior valor da segunda linha é {maior_segunda}")