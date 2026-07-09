def leiaInt(msg):
    while True:
        mensagem=(input(msg)).strip()
        if mensagem.isnumeric():
            return mensagem
        else:
            print("[ERRO] Valor não é um numero")

numero= leiaInt("Digite um valor numérico: ")
print(f"Você acabou de digitar o valor {numero}")

