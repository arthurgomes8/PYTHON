lista=[]
lista_mulheres=[]
lista_velhos=[]
temporario={}
media=qtd=0
while True:
    temporario["Nome"]=input("Nome: ")
    temporario["Sexo"]=input("Sexo: [F/M]").upper()
    if temporario["Sexo"]=="F":
        lista_mulheres.append(temporario['Nome'])
    temporario["Idade"]=int(input("Idade: "))
    media+=temporario["Idade"]
    qtd+=1
    lista.append(temporario.copy())
    temporario.clear()
    resposta=input("Quer cadastrar mais? [S/N]").upper()
    if resposta=="N":
        break
media=media/qtd
print(f"Foram cadastradas {qtd} pessoas")
print(f"A média de idade cadastrada é {media}")
print(f"Essa é a lista de mulheres cadastradas")
for c in lista_mulheres:
    print(c,end=" ")
print(f"Essa é a lista com a idade acima da média")
for c in lista:
    if c["Idade"]>=media:
        print(c)



