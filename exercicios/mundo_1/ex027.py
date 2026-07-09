nome_completo=input("\033[35mDigite seu nome compelto:\033[m ").strip()
if nome_completo.count(" ")>=1:

    particionando=nome_completo.split()
    primeiro_nome=particionando[0]
    ultimo_nome=particionando[-1]
    #ultimo_nome=particionando[len(particionando)-1]
    #ultimo_nome=particionando[-1] //Os dois sao a mesma coisa

    print(f"Ola {nome_completo}! \n Seu primeiro nome é {primeiro_nome} e",end=" ")
    print(f"seu ultimo nome é {ultimo_nome}")
else:
    print("ESCREVA O NOME CORRETO!!!")