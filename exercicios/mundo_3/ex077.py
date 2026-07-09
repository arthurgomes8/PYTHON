palavras=("aprender","programar","linguagem","python",
          "curso","gratis","estudar","praticar",
          "trabalahar","mercado","programador","futuro")
for c in palavras:
    print(f"\nNa palavra {c.upper()} temos ",end=" ")
    for letra in c:
        if letra in "aeiou":
            print(letra,end=" ")


    