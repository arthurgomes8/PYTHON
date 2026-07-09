def leiaDinheiro(str_money):
    while True:
        verificador=input(str_money).strip()
        if verificador.isnumeric():
            return verificador
        else:
            print("[ERRO]Valor Invalido!")