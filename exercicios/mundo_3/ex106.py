def ajuda(comando):
    help(comando)


def titulo(msg,cor=0):
    tam=len(msg)+4
    print("~"*tam)
    print(f"  {msg}")
    print("~"*tam)
while True:
    titulo("Sistema de ajuda PyHelp")
    resposta=input("Função ou Biblioteca > ")
    if resposta.upper()=="FIM":
        break
    else:
        ajuda(resposta)
titulo("Ate logo!")