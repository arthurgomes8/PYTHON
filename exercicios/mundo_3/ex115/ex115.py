from pathlib import Path
import pacote

arq = Path(__file__).parent / "cursoemvideo.txt"

if pacote.arquivoExiste(arq):
    print("Arquivo encontrado com sucesso")
else:
    print("Arquivo não encontrado")
    pacote.criarArquivo(arq)

while True:
    opcao = pacote.menu()
    if opcao==1:
        pacote.lerArquivo(arq)
    elif opcao==2:
        print("-"*30)
        print(f"{"NOVO CADASTRO":^30}")
        print("-"*30)
        nome=input("Nome: ")
        idade=pacote.leiaInt("Idade:")
        pacote.cadastrar(arq,nome,idade)
    elif opcao==3:
        break
print("Saindo...Volte Sempre!")