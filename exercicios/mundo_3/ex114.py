import urllib.request

try:
    urllib.request.urlopen("https://www.youtube.com.br")
except:
    print("O site não está acessível.")
else:
    print("Consegui acessar o site com sucesso!")