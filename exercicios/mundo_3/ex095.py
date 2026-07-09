rendimento=[]
temporario={}
gols=[]
tot_gol=0
while True:
    nome=input("Nome do Jogador: ")
    temporario["Nome"]=nome
    qtd=int(input(f"Quantas partidas {nome} jogou? "))
    for c in range(1,qtd+1):
        gol=int(input(f"Quantos gols na partida {c}? "))
        gols.append(gol)
        temporario["Gols"]=gols[:]
        tot_gol+=gol
        temporario["Total"]=tot_gol
    rendimento.append(temporario.copy())
    gols.clear()
    tot_gol=0
    temporario.clear()
    resposta=input("Quer continuar?[S/N] ").upper()
    if resposta=="N":
        break
print()
print("-="*30)
print(f"{"cod."}{"nome":^5}{"gols":^25}{"total":^20}")
for indice, c in enumerate(rendimento):
    print(f"{indice:<5}{c['Nome']:<15}{str(c['Gols']):<20}{c['Total']:^20}")
while True:
    escolha=int(input("Você quer mostrar o rendimento de qual jogador? [999 interrompe]"))
    if escolha == 999:
        break
    elif escolha < 0 or escolha >= len(rendimento):
        print("[ERRO] Jogador não detectado")
    else:
        print(f"{rendimento[escolha]["Nome"]} tem os gols {rendimento[escolha]["Gols"]} totalizando {rendimento[escolha]["Total"]} gols")
print("FINALIZANDO...")
print("Volte Sempre!")

        