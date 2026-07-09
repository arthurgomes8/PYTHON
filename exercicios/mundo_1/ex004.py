algo=input("Digite aluma coisa,pode ser oq voce quiser!:")
tipo=type(algo)

print(f"O que você digitou foi uma {tipo} (string)")
print("Foi apenas numeros?",algo.isnumeric())
print(f"Foi apenas letras? {algo.isalpha()}")
print("É alfanumérico?",algo.isalnum())
print(f"Tudo escrito em maisculo?{algo.isupper()}")
print("Tudo escrito em minusculo?",algo.islower())
print("Esta capitalizada?",algo.istitle()) #Letras maisculas e minusculas juntas

print("Essa foi a nossa gincana!")