soma=0
contador_numeros=0
for contador in range(1,501):
    if contador % 3==0 and contador%2==1:
        soma+=contador
        contador_numeros+=1
print(f"Entre 1 e 500,se somarmos os multiplos de 3 chegaremos no valor de {soma}")
print(f"No total foram {contador_numeros} numeros nesta faixa")