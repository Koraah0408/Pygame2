import pygame
import sys

pygame.init()

ancho, alto = 1000, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Colisión con cambio de color")

BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)

# Jugador
jugador_rect = pygame.Rect(100, 100, 50, 50)
jugador_color = AZUL

# Objetivo
objetivo_rect = pygame.Rect(400, 300, 70, 70)

# Velocidad del jugador
velocidad = 5

reloj = pygame.time.Clock()

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    
    # Movimiento del jugador
    if teclas[pygame.K_LEFT]:
        jugador_rect.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        jugador_rect.x += velocidad
    if teclas[pygame.K_UP]:
        jugador_rect.y -= velocidad
    if teclas[pygame.K_DOWN]:
        jugador_rect.y += velocidad
    
    # Detectar colisión
    if jugador_rect.colliderect(objetivo_rect):
        jugador_color = VERDE
    else:
        jugador_color = AZUL
    
    ventana.fill(BLANCO)
    
    # Dibujar objetivo
    pygame.draw.rect(ventana, ROJO, objetivo_rect)
    
    # Dibujar jugador
    pygame.draw.rect(ventana, jugador_color, jugador_rect)
    
    pygame.display.flip()
    reloj.tick(60)