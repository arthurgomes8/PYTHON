n1=float(input("Digite sua primeira nota: "))
n2=float(input("Digite sua segunda nota: "))
media=(n2+n1)/2

if media < 5.0:
    print(f"Com a sua média de {media} você esta \033[31mREPROVADO\033[m")
    print(f"Para seu saber,faltaram no minimo {5-media} pontos para recuperação")
elif media>=5.0 and media<=6.9:
    print(f"Com a sua média de {media} voce esta de \033[33mRECUPERAÇÃO\033[m")
    print(f"Para seu saber,faltaram no minimo {7-media} pontos para passar direto")
else:
    print(f"Com a sua média de {media} você esta \033[32mAPROVADO\033[m")
    print("Parabens!")