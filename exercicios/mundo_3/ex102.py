def fatorial(numero=1,show=0):
    """
    ->Calcula o fatorial de um numero
    :parametro numero: O numero a ser calculado
    :parametro show: (Opcional) Mostar ou não a conta
    :return: O valor do fatorial de um numero
    """
    fat=1
    if show==0:
        for c in range(numero,0,-1):
            fat*=c
        return(f"O fatorial de {numero} é igual a {fat}")
    if show>=1:
        for c in range (numero,0,-1):
             fat*=c
             print(f"{c}",end="*")
        return(f"O fatorial de {numero} é igual a {fat}")
num=int(input("Qual numero vc quer calcular? "))
Show=int(input("Voce quer ver como funciona o calculo? (1 SIM,0 NÃO)"))
print(fatorial(num,Show))
