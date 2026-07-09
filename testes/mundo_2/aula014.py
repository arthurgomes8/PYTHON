# for contador in range(1,10):
#     print(contador)

# c=1
# while c<=10:
#     print(c)
#     c+=1

# n=1
# while n!=0:
#     n=int(input("Digite um valor:"))
# print("Fim")

# resposta="S"
# while resposta =="S":
#    int(input("Digite um valor: "))
#    resposta=str(input("Quer coninuar[S/N]")).upper()
# print("Fim")

n=1
impar=0
par=0
while n!=0:
    n=int(input("Digite um valor: "))
    if (n!=0):
        if(n%2==0):
            par+=1
        else:
            impar+=1
print("Acabou")
print(f"No total foram {par} pares e {impar} impares")