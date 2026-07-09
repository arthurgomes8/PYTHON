from math import pow,sqrt

cateto_adjacente=int(input("Digite o valor do cateto adjacente:"))
cateto_oposto=int(input("Digite o valor do cateto oposto:"))

soma=(pow(cateto_adjacente,2)) + (pow(cateto_oposto,2))
resultado=sqrt(soma)

print(f"O valor da hipotenusa com os catetos sendo {cateto_adjacente},{cateto_oposto} é igual a {resultado}")
