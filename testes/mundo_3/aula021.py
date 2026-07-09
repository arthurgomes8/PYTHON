# help(input)
# print(input.__doc__)


# def contador(i,f,p):
#    """
#    ->Faz uma contagem e mostra na tela
#    :parametro i : inicio da contagem
#    :parametro f: fim da contagem
#    :parametro p: passo da contagem
#    :return: sem return
#    """
#     c=i
#     while c<=f:
#         print(f"{c}",end=" ")
#         c+=p
#     print("FIM!")

# help(contador)

# def somar(a=0,b=0,c=0):
#     """
#     ->Faz a soma de três valores e mostra o valor na tela
#     """
#     s=a+b+c
#     print(f"A soma vale {s}")

# somar(3,4)
# somar(1,2,3)

# def teste(b):
#     global a
#     a=8
#     c=2
#     print(f"A dentro vale {a}")
#     print(f"B dentro vale {b}")  #DUAS VARIAVEIS A COM VALORES DIFERENTES,UM A GLOBAL E UM A LOCAL
#     print(f"C dentro vale {c}")  #A NAO SER QUE VOCE COLOQUE UM GLOBAL A,QUE VAI FAZER COM QUE O A LOCAL SE ASSUMA COMO GLOBAL E ALTERE O VALOR DO A
# a=5
# teste(a)
# print(f"A fora vale {a}")


def fatorial(x=1):
    fat=1
    for c in range(x,0,-1):
        fat*=c
    return(fat)
n=int(input("Digite um numero: "))
print(f"O fatorial de {n} é {fatorial(n)}")

def Par(x):
    if x%2==0:
        return True
    else:
        return False
num=int(input("Digite um numero: "))
if Par(num):
    print("É Par!")
else:
    print("É Impar!")


