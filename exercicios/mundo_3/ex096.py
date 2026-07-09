def area(l,c):
    metragem=l*c
    print(f"A area de um terreno {l}x{c} tem a metragem igual a {metragem}m²")



largura=float(input("Qual a largura de seu terreno? "))
comprimento=float(input("Qual o comprimento de seu terreno? "))
area(largura,comprimento)