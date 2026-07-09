resposta=""
while resposta =="":
    n1=int(input("Digite o 1º valor: "))
    n2=int(input("Digite o 2º valor: "))
    print("Ok,agora com esses dois valores o que você deseja fazer?")
    print("[1]Somar os valores")
    print("[2]Multiplicar os valores")
    print("[3]Saber qual o maior valor")
    print("[4]Digitar novos numeros")
    print("[5]Sair do programa")
    escolha=int(input("Qual opção vc escolhe?: "))
    if escolha == 1:
        print(f"A soma entre os dois valores é igual a {n1+n2}")
    elif escolha == 2:
        print(f"O produto dos dois valores é {n1*n2}")
    elif escolha == 3:
        if n1>n2:
            print(f"O numero {n1} é o maior digitado")
        else:
            print(f"O valor {n2} é o maior digitado")
    elif escolha == 4:
        print("Ok,prossiga digitando os valores novamente")
    elif escolha == 5:
        resposta=1
    else:
        print("[ERRO]Opção Invalida")
        print("Reiniciando sistema...")
print("Até mais usuario!")