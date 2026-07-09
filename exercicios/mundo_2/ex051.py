print("="*30)
print(f"{"10 TERMOS DE UMA PA":^20}")
print("="*30)


primeiro_termo=int(input("Qual é o primeiro termo da Progressão Aritmética?: "))
razao=int(input("E qual é sua razão?: "))
contador_2=1
decimo_termo=primeiro_termo + (10-1) * razao

for contador in range(primeiro_termo,decimo_termo,razao):
    print(f"O {contador_2} termo da PA é {contador}")
    contador_2+=1
print("FIM!")