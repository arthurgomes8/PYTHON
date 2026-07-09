print("Voce sabe quantos numeros pares existem entre 1 e 50?")
print("Vou te mostrar")
soma=0
for contador in range(2,51,2):
    print(contador,end=" ")
    soma+=1
print(f"No total,neste intervalo temos {soma} numeros pares.")