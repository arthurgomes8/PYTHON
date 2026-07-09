nome_completo=input("Digite seu nome completo:").strip()
nome_partes=nome_completo.split()

print(f"Seu nome em maisculas: {nome_completo.upper()}")
print(f"Seu nome em minusculas: {nome_completo.lower()}")
print(f"Seu nome tem {len(nome_completo) - nome_completo.count(" ")} letras")
print(f"Seu primeiro nome tem {len(nome_partes[0])} letras")