def notas(*notes,situacao=False):
    dicionario={}
    maior=notes[0]
    menor=notes[0]
    soma=0
    for c in notes:
        if c>maior:
            maior=c
        if c<menor:
            menor=c
        soma+=c
    media=soma/len(notes)
    dicionario["Quantidade"]=len(notes)
    dicionario["Media"]=media
    dicionario["Maior"]=maior
    dicionario["Menor"]=menor
    if situacao and media >= 5:
        dicionario["Situação"] = "BOA"
    elif situacao:
        dicionario["Situação"] = "RUIM" 
    return dicionario
    


resposta=notas(5.5,9.5,10,6.5,situacao=True)
print(resposta)