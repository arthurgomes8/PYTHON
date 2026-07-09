nome=input("Qual seu nome?: ")

if nome == "Arthur":
    print("Nome bonitão eim kkkk")
elif nome == "Joao" or "Maria":
    print("Seu nome é bem popular")
elif nome in ("Ana","Paula","Jessica","Gabriela"):
    print("Nome feminino bonito")
else:
    print("Nome comum!")
print(f"Tenha um bom dia,\033[32m{nome}\033[m!")