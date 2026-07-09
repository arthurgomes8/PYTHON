# filme={"titulo":"Star Wars", "ano":1967,"diretor": "George Lucas"}
# for k,v in filme.items():
#     print(f"O {k} é {v}")

# brasil=[]
# estado1={"UF":"Minas Gerais","SIGLA":"MG"}
# estado2={"UF":"São Paulo","SIGLA":"SP"}
# brasil.append(estado1)
# brasil.append(estado2)
# print(brasil[0]["UF"])

brasil=[]
estados={}

for c in range(2):
    estados["UF"]=input("Qual o estado?")
    estados["SIGLA"]=input("Qual a sigla?")
    brasil.append(estados.copy())
for c in brasil:
    print(f"Estado de {c["UF"]} ")
    print(f"Sigla {c["SIGLA"]}")