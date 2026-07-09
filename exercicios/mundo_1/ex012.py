preço_antigo=int(input("Quanto que estava o preço?"))
desconto=int(input("Qual era o desconto?"))
descontaçao=(desconto*preço_antigo)/100
preço_desconto=preço_antigo-descontaçao

print(f"O preço com desconto fica \033[31m{preço_desconto}\033[m!")