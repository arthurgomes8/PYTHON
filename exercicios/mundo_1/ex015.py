dias_alugados=int(input("Quantos dias você tem de aluguel com seu carro?"))
rodados=float(input("Quantos kms voce rodou nesse periodo?"))
pagando=(dias_alugados*60) + (rodados*0.15)

print(f"Você rodou {rodados} durante um periodo de {dias_alugados} dias")
print(f"Então você nos deve \033[35;43mR${pagando}\033[m")