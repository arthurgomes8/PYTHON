# from random import randint
# from time import sleep
# sorte=[]
# temporario={}
# rank1=rank2=rank3=rank4=0
# p_rank1=""
# p_rank2=""
# p_rank3=""
# p_rank4=""

# for c in range (1,5):
#     temporario["Jogador"]=input("Nome do Jogador: ")
#     print(f"Jogando o dado do jogador {temporario['Jogador']}...")
#     temporario["Dado"]=randint(1,20)
#     sorte.append(temporario.copy())
# for c in sorte:
#     print(f"{c["Jogador"]} tirou {c["Dado"]}")

from operator import itemgetter
from random import randint
from time import sleep

sorte = [
    {"Jogador": input("Nome do Jogador: "), "Dado": randint(1,20)},
    {"Jogador": input("Nome do Jogador: "), "Dado": randint(1,20)},
    {"Jogador": input("Nome do Jogador: "), "Dado": randint(1,20)},
    {"Jogador": input("Nome do Jogador: "), "Dado": randint(1,20)}
]

ranking = sorted(sorte, key=itemgetter("Dado"), reverse=True)
print("Ranking dos jogadores")
for j,d in enumerate(ranking):
    print(f"Na {j+1}º posição temos {d["Jogador"]} que tirou {d["Dado"]} nos dados")
    sleep(1)

