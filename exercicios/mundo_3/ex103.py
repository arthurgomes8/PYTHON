def ficha(nome="<desconhecido>",gol="0"):
    return (f"O jogador {nome} fez {gol} gol(s) no campeonato.")

jogador=input("Qual o nome do jogador? ").strip()
golos=input("Numero de Gols: ").strip()
if jogador=="" and golos=="":
    print(ficha())
elif jogador=="":
    print(ficha(gol=golos))
elif golos=="":
    print(ficha(jogador))
else:
    print(ficha(jogador,golos))
