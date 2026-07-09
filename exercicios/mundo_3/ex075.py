tupla=()
for c in range(1,5):
    numero=int(input("Digite um valor: "))
    tupla=tupla + (numero,) # Essa virgula tem que estar pq quando a tupla so tem um elemento tem que ter uma virgula junto

print(tupla)
print(f"O numero 9 apareceu {tupla.count(9)} vezes")
if 3 in tupla:
    print(f"O numero 3 apareceu na posição {tupla.index(3+1)}")
else:
    print("O valor 3 nao foi digitado em nenhuma posição")
print("Os valores pares digitados foram: ")
for n in tupla:
    if n%2==0:
        print(n,end=" ")
print("")
print("FIM!")
