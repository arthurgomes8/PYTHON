maiorIdade=qtdHomens=novinhas=0
while True:
    print("CADASTRE UMA PESSOA")
    idade=int(input("Quantos anos? "))
    sexo=input("Homem ou Mulher [M/F]: ").upper()
    if idade >18:
        maiorIdade+=1
    if sexo=="M":
        qtdHomens+=1
    if sexo=="F" and idade<20:
        novinhas+=1
    resposta=input("Vai cadastrar mais?:[S/N] ").upper()
    if resposta=="N":
        break
print(f"No total foram cadastrados {maiorIdade} maiores de idade")
print(f"No total {qtdHomens} homens foram cadastrados")
print(f"No total {novinhas} mulheres com menos de 20 anos foram cadastradas")