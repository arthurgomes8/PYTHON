dicionario={}
dicionario["Aluno"]=input("Qual o nome do aluno? ")
media=float(input("Qual sua média? "))
dicionario["Média"]=media
if media >= 5.0:
    dicionario["Situação"]="APROVADO"
else:
    dicionario["Situação"]="REPROVADO"
print(f"O aluno {dicionario['Aluno']} com a média {dicionario['Média']} esta {dicionario['Situação']}")