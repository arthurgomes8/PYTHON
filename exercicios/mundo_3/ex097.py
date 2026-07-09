def escreva(msg):
    tamanho=len(msg)+2
    print("~"*tamanho)
    print(f"{msg:^{tamanho}}")
    print("~"*tamanho)



mensagem=(input("Qual o seu recado? "))
escreva(mensagem)