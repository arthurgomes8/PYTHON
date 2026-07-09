# def mostraLinha():
#     print("-"*20)


# def mensagem(msg):
#     print(msg)

# mostraLinha()
# mensagem("As funções sao TOP!")
# mostraLinha()
# mensagem("Sao muito uteis!")
# mostraLinha()

# def ParOuImpar(x):
#     if x%2==0:
#         print(f"{x} é um numero PAR")
#     else:
#         print(f"{x} é um numero IMPAR")

# numero=int(input("Qual numero vc quer analisar? "))
# ParOuImpar(numero)

# def soma(a=0,b=0):
#     print(f"A={a} B={b}")
#     s=a+b
#     print(f"A + B = {s}")

# soma(b=2,a=3)

# def somador(*num):
#     s=0
#     for c in num:
#         s+=c
#     print(f"A soma dos valores deu {s}")

# somador(1,2,3,4)
# somador(0,2)

def dobra(lista):
    for indice,c in enumerate(lista):
        lista[indice]*=2

valores=[1,2,3,4]
dobra(valores)
print(valores)