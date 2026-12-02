import pygame


pygame.init()

ANCHO = 800
ALTO = 600

surface = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("aplicando delta time")

clock = pygame.time.Clock()
FPS = 60

NEGRO = (20, 20, 20)
AZUL = (0, 50, 255)

jugador = pygame.Rect(300, 300, 50, 50)
velocidad = 300 # pixeles por segundo


ejecutando = True

while ejecutando:

    # Controlar tiempo
    delta_time = clock.tick(FPS) / 1000

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_a]:
        jugador.x -= velocidad * delta_time

    if teclas[pygame.K_d]:
        jugador.x += velocidad * delta_time

    if teclas[pygame.K_w]:
        jugador.y -= velocidad * delta_time

    if teclas[pygame.K_s]:
        jugador.y += velocidad * delta_time

    surface.fill(NEGRO)

    pygame.draw.rect(surface, AZUL, jugador)

    pygame.display.flip()

pygame.quit()
