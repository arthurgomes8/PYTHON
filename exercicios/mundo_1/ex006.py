x=int(input("Digite um numero:"))
dobro=x*2
triplo=dobro+x

print(f"O numero digitado foi o {x}")
print(f" Seu dobro é \033[31m{dobro}\033[m \n seu triplo é \033[32m{triplo}\033[m \n e sua raiz quadrada deu \033[34m{x**(1/2):.2f}\033[m")