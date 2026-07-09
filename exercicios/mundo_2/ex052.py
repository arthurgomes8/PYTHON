numero=int(input("Digite um numero: "))
soma=0
for contador in range (1,numero+1):
    if numero % contador==0:
        print(f"\033[33m{contador}\033[m",end=" ")
        soma+=1
    else:
        print(f"\033[31m{contador}\033[m",end=" ")
if soma==2:
    print(f"\nO numero \033[32m{numero}\033[m foi dividido apenas por 1 e ele mesmo ({numero}) \033[32mlogo é um NUMERO PRIMO!\033[m")
else:
    print(f"\nO numero \033[31m{numero}\033[m foi dividido {soma} vezes,logo \033[31mNÃO é um numero primo.\033[m")
