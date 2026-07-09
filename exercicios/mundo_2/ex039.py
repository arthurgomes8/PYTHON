from datetime import date
print("\033[32mSistema do Exercito Brasileiro\033[m")
ano_nascimento=int(input("Digite o ano de seu nascimento: "))
ano_atual=date.today().year

if ano_atual-ano_nascimento == 18:
    print("Soldado,prepare sua farda e venha se alistar a nós de imediato!")
elif ano_atual-ano_nascimento >=19:
    tempo=(ano_atual-ano_nascimento)-18
    print("SOLDADO,COMPAREÇA AO QUARTEL AGORA!")
    print(f"VOCÊ ESTA {tempo} ANOS ATRASADOS!!!")
    print(f"VOCÊ DEVERIA TER SE ALISTADO NO ANO DE {ano_atual-tempo}")
elif ano_atual-ano_nascimento <=17:
    tempo=18-(ano_atual-ano_nascimento)
    print("Aproveite enquanto a tempo, sua hora ainda vai chegar!")
    print(f"Ainda falta para você {tempo} anos.")
    print(f"Somente vai se alistar no ano de {tempo+ano_atual}")
else:
    print("[ERRO]Data Invalida")