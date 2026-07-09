x=int(input("Qual numero você quer ver a tabuada?: "))

for contador in range (1,11):
    print(f"{x} * {contador} = {x*contador:-^10}")
print("Acabou")