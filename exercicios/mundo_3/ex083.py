lista=[]
expressao=input("Digite sua expressão matematica: ")
for c in expressao:
    if c=="(":
        lista.append("(")
    elif c==")":
        if len(lista)>0:
            lista.pop()
        else:
            lista.append(")")
if len(lista)>0:
    print("Sua expressão esta ERRADA!")
else:
    print("Sua expressão esta CORRETA")


