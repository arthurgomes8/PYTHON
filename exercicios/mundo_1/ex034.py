salario_atual=float(input("Qual seu salario hoje: "))

if salario_atual>1250.50:
    salario_aumento=(salario_atual*10/100)+salario_atual
    print(f"Com aumento voce passa a ganhar {salario_aumento}R$")
else:
    salario_aumento=(salario_atual*15/100)+salario_atual
    print(f"Com aumento voce passa a ganhar {salario_aumento}R$")
    