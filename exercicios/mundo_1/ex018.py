import math

angulo=int(input("Digite o  valor do angulo desejado:"))
angulo_radiano=math.radians(angulo)
seno=math.sin(angulo_radiano)   
cosen=math.cos(angulo_radiano)
tgnt=math.tan(angulo_radiano)

print(f"O valor do seno é \033[7m{seno:.2f}\033[m")
print(f"O valor do cosseno é \033[7m{cosen:.2f}\033[m")
print(f"O valor da tangete é \033[7m{tgnt:.2f}\033[m")