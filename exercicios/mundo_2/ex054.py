from datetime import date
ano_atual=date.today().year
maiores=0
menores=0
for contador in range(1,8):
    ano_nascimento=int(input("Digite o ano de seu nascimento: "))
    if ano_atual-ano_nascimento>=18:
        maiores+=1
    else:
        menores+=1
print(f"No total temos {maiores} maiores, e {menores} menores")