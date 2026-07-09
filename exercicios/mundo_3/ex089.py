from time import sleep
lista=[]
lista_temporaria=[]
while True:
    nome=input("Qual o nome do aluno? ")
    lista_temporaria.append(nome)
    n1=int(input("Nota 1: "))
    lista_temporaria.append(n1)
    n2=int(input("Nota 2: "))
    lista_temporaria.append(n2)
    lista.append(lista_temporaria[:])
    lista_temporaria.clear()

    resposta=input("Quer cadastrar mais alunos? [S/N]").upper()
    if resposta=="N":
        break
print("-="*30)
print("ALUNOS CADASTRADOS COM SUCESSO")
print("-="*30)
sleep(1)
print(f"{"No.":<5} NOME {"MÉDIA":>20}")
print("-"*40)
for indice,c in enumerate(lista):
    print(f"{indice:<5} {c[0]} {(c[1]+c[2])/2:>20}")
print("-"*40)
while True:
    aluno=int(input("Você quer mostrar a nota de qual aluno? [999 interrompe]"))
    if aluno == 999:
        break
    elif aluno < 0 or aluno >= len(lista):
        print("[ERRO] Aluno não detectado")
    else:
        print(f"{lista[aluno][0]} tem as notas {lista[aluno][1]} e {lista[aluno][2]}")
print("FINALIZANDO...")
print("Volte Sempre!")



