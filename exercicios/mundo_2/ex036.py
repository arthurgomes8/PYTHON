emprestimo=float(input("Qual o valor do imovél?: "))
salario=float(input("Qual é sua renda mensal?: "))
duração=int(input("Em quantos anos vai financiar?: "))
calculo_prestação=emprestimo/(duração*12)

if calculo_prestação <= (30/100) * salario:
    print("Emprestimo Cedido!")
    print(f"Durante {duração} você vai pagar mensalmente {calculo_prestação}R$")
else:
    print("Emprestimo Negado!")