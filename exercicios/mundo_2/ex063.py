#FIZ SOZINHO!!! :D
print("-"*20)
print("Sequencia de Fibonacci")
print("-"*20)

quantidade=int(input("Quantos termos você quer mostrar? "))
contador=1
t1=0
t2=1
t3=0
print("~"*quantidade*3)
while contador <= quantidade:
    print(f"{t3}",end="->")
    t1=t2
    t2=t3
    t3=t1+t2
    contador+=1
print("FIM!")
print("~"*quantidade*3)
