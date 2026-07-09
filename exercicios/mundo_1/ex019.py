import random
import emoji

nome1=input("Primeiro aluno: ")
nome2=input("Segundo aluno: ")
nome3=input("Terceiro aluno: ")
nome4=input("Quarto aluno: ")

sorteio=random.choice([nome1,nome2,nome3,nome4])

print(emoji.emojize(f"O nome sorteado foi o {sorteio},que sorte eim.Vai la limpar o quadro :face_with_tears_of_joy:"))
