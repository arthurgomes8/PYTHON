from datetime import date
ano_nascimento=int(input("Em qual ano você nasceu?: "))
ano_atual=date.today().year

if ano_atual-ano_nascimento <=9:
    proxima_categoria=9-(ano_atual-ano_nascimento)
    print("Voce esta na categoria Mirim")
    print(f"Falta {proxima_categoria} anos para a proxima categoria")
elif ano_atual-ano_nascimento <=14:
    proxima_categoria=14-(ano_atual-ano_nascimento)
    print("Voce esta na categoria infantil")
    print(f"Falta {proxima_categoria} anos para a proxima categoria")
elif ano_atual-ano_nascimento <=19:
    print("Voce esta na categoria junior")
    print(f"Falta 1 ano para a proxima categoria")
elif ano_atual-ano_nascimento ==20:
    print("Voce esta na categoria Senior")
    print(f"Falta 1 ano para a proxima categoria")
else:
    print("Voce esta na categoria Master")
print(f"Voce tem {ano_atual-ano_nascimento} anos de idade")
