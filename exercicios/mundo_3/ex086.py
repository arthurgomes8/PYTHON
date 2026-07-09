# matriz=[[],[],[]]
# for c in range(1,10):
#     valor=int(input(f"Digite o {c}º valor da matriz: "))
#     if c <=3:
#         matriz[0].append(valor)
#     elif c<=6:
#         matriz[1].append(valor)
#     else:
#         matriz[2].append(valor)
# print("Aqui esta a sua matriz!")
# print(matriz[0])
# print(matriz[1])
# print(matriz[2])

matriz=[[],[],[]]
for l in range (3):
    for c in range (3):
        valor=int(input(f"Digite o valor de {l,c}: "))
        if l==0:
            matriz[0].append(valor)
        elif l==1:
            matriz[1].append(valor)
        elif l==2:
            matriz[2].append(valor)
for l in range(3):
    for c in range(3):
        print(f"{matriz[l][c]:^5}",end="")
    print()