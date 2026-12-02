import pygame

# DIMENSIONES DE PANTALLA
ANCHO = 800
ALTO = 600

# COLORES
NEGRO = (20, 20, 20)
AZUL = (0, 50, 255)

# fps
FPS = 60

# INICIALIZACION DE PYGAME
pygame.init()

sourface = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Movimiento del jugador")

clock = pygame.time.Clock()

# Jugador
velocidad = 5
jugador = pygame.Rect(300, 300, 50, 50)

# bucle principal
ejecutando = True

while ejecutando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

    # Gestion del movimiento
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_a]:
        jugador.x -= velocidad

    if teclas[pygame.K_d]:
        jugador.x += velocidad

    if teclas[pygame.K_s]:
        jugador.y += velocidad

    if teclas[pygame.K_w]:
        jugador.y -= velocidad

    # dibujado
    sourface.fill(NEGRO)
    pygame.draw.rect(sourface, AZUL, jugador)

    # actualizacion
    pygame.display.flip()

    # Control de fps
    clock.tick(60)

pygame.quit()
