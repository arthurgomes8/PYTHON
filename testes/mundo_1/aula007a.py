x=int(input("Digite um numero:"))
y=int(input("Digite mais um valor:"))
pi=3.1415
s=x+y
m=x*y
d=x/y
dInt=x//y
e=x**2

print(f"Pi é {pi:.7f}" ,end="")
print(f"A soma dos valores é igual a {s}")
print(f"A multiplicação é \n igual a {m}")
print(f"A divisão (float) deu {d}")
print(f"A divisão (int) deu {dInt}")
print(f"Elevando os dois numeros temos {e}")