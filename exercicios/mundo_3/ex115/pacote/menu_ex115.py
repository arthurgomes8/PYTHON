def menu():
    print("-"*30)
    print(f"{"MENU":^30}")
    print("-"*30)
    print("\033[33m1 -\033[m \033[34mVer pessoas cadastradas\033[m")
    print("\033[33m2 -\033[m \033[34mCadastrar nova pessoa\033[m")
    print("\033[33m3 -\033[m \033[34mSair do sistema\033[m")
    print("-"*30)
    while True:
        try:
            opcao=int(input("\033[33mSua opção:\033[m "))
        except ValueError,TypeError:
            print("\033[31m[ERRO] Valor Invalido\033[m")
        else:
            return opcao
        