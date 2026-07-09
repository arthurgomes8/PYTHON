# while True:
#     try:
#         numero = int(input("Digite um número: "))
#         resultado = 10 / numero 

#     except ValueError:
#         print("Digite um número válido.")

#     except ZeroDivisionError:
#         print("Não divida por zero.")

#     else:
#         print(f"Resultado = {resultado}")

try:
    numero = int(input("Número: "))

except Exception as erro:
    print("Erro:", erro.__class__)