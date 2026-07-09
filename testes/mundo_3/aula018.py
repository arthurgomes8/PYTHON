# lista=[["PEDRO",22],["MARIA",19],["JOÃO",32]]
# for c in lista:
#     print(f"O {c[0]} tem {c[1]} anos de idade")


# teste=[]
# teste.append("ARTHUR")
# teste.append(19)
# galera=[]
# galera.append(teste[:])
# teste.append("MARIA")
# teste.append(20)
# print(galera)

galera=[]
dados=[]
for c in range(3):
    dados.append(input("Qual seu nome? "))
    dados.append(int(input("Qual sua idade? ")))
    galera.append(dados[:])
    dados.clear()
for i in galera:
    if i[1]>20:
        print(f"{i[0]} Maior de idade")
    else:
        print(f"{i[0]} Menor de idade")
