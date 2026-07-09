def leiaInt(msg):
    while True:
        try:
            x=int(input(msg))
        except ValueError:
            print("\033[31m[ERRO] Valor inteiro inválido\033[m")
        except KeyboardInterrupt:
            print("\033[31m [ERRO] O usuario preferiu nao digitar nenhum numero\033[m")
            x=0
            return x
        else:
            return x

def leiaFloat(msg):
    while True:
        try:
            x=float(input(msg))
        except ValueError:
            print("\033[31m[ERRO] Valor real inválido\033[m")
        except KeyboardInterrupt:
            print("\033[31m [ERRO] O usuario preferiu nao digitar nenhum numero\033[m")
            x=0
            return x
        else:
            return x