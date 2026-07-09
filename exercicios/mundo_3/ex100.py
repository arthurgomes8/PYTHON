from random import randint
def sortear():
    lista=[randint(1,10),randint(1,10),randint(1,10),randint(1,10),randint(1,10)]
    somaPar(*lista)

def somaPar(*numeros):
    lista_par=[]
    soma=0
    for c in numeros:
        if c%2==0:
            lista_par.append(c)
            soma+=c
    print(f"Esse foram os numeros sorteados {numeros}")
    print(f"Dentre os sorteados os numeros PARES são {lista_par}")
    print(f"A soma dos PARES é igual a {soma}")


    
sortear()