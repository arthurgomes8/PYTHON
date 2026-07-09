n=qtd=s=0
while True:
    n=int(input("Digite um numero (999 para parar): "))
    if n == 999:
        break
    s+=n
    qtd+=1
print(f"Com os {qtd} valores digitados a soma entre eles foi igual a {s}")