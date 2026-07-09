import pygame

pygame.init()

# Tela
largura, altura = 600, 400
janela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Pong simples")

# Cores
branco = (255, 255, 255)
preto = (0, 0, 0)

# Raquetes
raquete1 = pygame.Rect(20, 150, 10, 80)
raquete2 = pygame.Rect(570, 150, 10, 80)

# Bola
bola = pygame.Rect(300, 200, 10, 10)
vel_bola_x = 4
vel_bola_y = 4

# Velocidade
vel_raquete = 6

clock = pygame.time.Clock()
rodando = True

while rodando:
    clock.tick(60)
    janela.fill(preto)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Controles jogador 1 (W/S)
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_w]:
        raquete1.y -= vel_raquete
    if teclas[pygame.K_s]:
        raquete1.y += vel_raquete

    # Controles jogador 2 (setas)
    if teclas[pygame.K_UP]:
        raquete2.y -= vel_raquete
    if teclas[pygame.K_DOWN]:
        raquete2.y += vel_raquete

    # Movimento da bola
    bola.x += vel_bola_x
    bola.y += vel_bola_y

    # Colisão topo/baixo
    if bola.top <= 0 or bola.bottom >= altura:
        vel_bola_y *= -1

    # Colisão com raquetes
    if bola.colliderect(raquete1) or bola.colliderect(raquete2):
        vel_bola_x *= -1

    # Desenhar objetos
    pygame.draw.rect(janela, branco, raquete1)
    pygame.draw.rect(janela, branco, raquete2)
    pygame.draw.ellipse(janela, branco, bola)

    pygame.display.flip()

pygame.quit()