media=0
novinhas=0
nome_velho=""
idade_velho=0

for contador in range(1,5):
    print(f"Começando a cadastrar o {contador}º colaborador")
    sexo=input("Homem ou Mulher [M/F]")
    nome=input("Qual seu nome: ")
    idade=int(input("Quantos anos você tem: "))
    if idade>idade_velho and (sexo=="M" or sexo=="m"):
        idade_velho=idade
        nome_velho=nome
    if (sexo=="F" or sexo=="f") and idade<20:
        novinhas+=1
    media+=idade
print(f"A media das idades é {media/4}")
print(f"O homem mais velho tem {idade_velho} e se chama {nome_velho}")
print(f"Temos {novinhas} mulheres com menos de 20 anos")
    

    