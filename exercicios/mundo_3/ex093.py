rendimento={}
gols=[]
tot_gol=0
rendimento["Nome"]=input("Nome do Jogador: ")
qtd=int(input(f"Quantas partidas {rendimento["Nome"]} jogou:"))
for c in range(1,qtd+1):
    gol=int(input(f"Quantos gols {rendimento["Nome"]} fez na {c}º partida? "))
    gols.append(gol)
    tot_gol+=gol
rendimento["Gol"]=gols[:]
rendimento["Total"]=tot_gol
print(f"O {rendimento['Nome']} jogou {qtd} partidas")
for c in range(qtd):
    print(f"--> Na partida {c+1},ele fez {rendimento['Gol'][c]}")
print(f"Foi um total de {rendimento['Total']} gols.")