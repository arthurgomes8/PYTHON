resposta="S"
soma=0
qtd=0
media=0
maior=0
menor=1
while resposta == "S":
    valor=int(input("Digite um valor: "))
    qtd+=1
    soma+=valor
    if valor > maior:
        maior=valor
    if valor < menor:
        menor=valor
    media=soma/qtd
    resposta=input("Quer adicionar mais valores [S/N]? ").upper()
print(f"Foram digitados {qtd} valores, onde a média foi igual a {media}")
print(f"Dentre os valores digitados o maior foi ({maior}) e o menor ({menor})")
print("FIM")
    
