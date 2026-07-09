from time import sleep

def contador (inicio,fim,passo):
    for c in range(inicio,fim+1,passo):
        print(c,end=" ",flush=True)
        sleep(0.5)
    print("FIM!")

print("Contando de 1 a 10")
contador(1,10,1)
print("Contando de 10 a 1 de 2 em 2")
contador(10,0,-2)
print("Agora que você sabe o funcionamento,você que manda!")
i=int(input("Voce quer começar a contagem por qual numero? "))
f=int(input("Voce quer terminar em qual numero? "))
p=int(input("E o passo? "))
if p==0:
    p=1
if p>0:
    if i>f:
        p*=-1
contador(i,f,p)
