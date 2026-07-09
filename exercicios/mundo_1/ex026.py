frase=input("Digite uma frase aleatoria: ").strip()
contador_a=frase.upper().count("A")
primeiro_a=frase.upper().find("A")
ultimo_a=frase.upper().rfind("A")

print(f"Você usou a letra A {contador_a} vezes ")
print(f"A letra A apareceu pela primeira vez na posição {primeiro_a + 1} ")
print(f"A letra A apareceu pela ultima vez na posição {ultimo_a + 1}")