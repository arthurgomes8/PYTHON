from datetime import date
ano_atual=date.today().year
cadastro={}

cadastro["Nome"]=input("Nome: ")
ano_nascimento=int(input("Ano de Nascimento: "))
cadastro["Idade"]=ano_atual-ano_nascimento
ctps=int(input("CTPS: (0 se não tiver)"))
cadastro["CTPS"]=ctps
if ctps!=0:
    cadastro["Contratação"]=int(input("Ano de contratação: "))
    cadastro["Salario"]=int(input("Salario:R$"))

cadastro["Aposentadoria"]=ano_atual+35
for k,v in cadastro.items():
    print(k,v)