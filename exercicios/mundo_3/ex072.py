x=("ZERO","UM","DOIS","TRÊS","QUATRO","CINCO","SEIS","SETE","OITO","NOVE","DEZ")
y=("ONZE","DOZE","TREZE","QUATORZE","QUINZE","DEZESSEIS","DEZESETE","DEZOITO","DEZENOVE","VINTE")
n_extenso=x+y


while(True):
    n_digitado=int(input("Digite um valor entre 0 e 20: "))
    if n_digitado>=0 and n_digitado<=20:
        print(f"Você digitou o numero {n_extenso[n_digitado]}")
        break
