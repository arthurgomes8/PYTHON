import random

lista_alunos=["José","Helena","Renato","Célia"]
ordem_sorteio=random.sample(lista_alunos,k=len(lista_alunos))

print("A ordem antes do sorteio era essa")
print(lista_alunos)
print("Vamos lá para a ordem de apresentação que vai ser a seguinte!")
print(ordem_sorteio)

