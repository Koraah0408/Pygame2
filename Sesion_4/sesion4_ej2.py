import pygame
import sys

pygame.init()

ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Animacion de pulsacion")

BLANCO = (255, 255, 255)
MORADO = (128, 0, 128)

# Circulo pulsante
circulo_x = ancho // 2
circulo_y = alto // 2
radio = 20
creciendo = True
velocidad_crecimiento = 1

# Configurar FPS
reloj = pygame.time.Clock()

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Actualizar radio
    if creciendo:
        radio += velocidad_crecimiento
        if radio >= 50:
            creciendo = False
    else:
        radio -= velocidad_crecimiento
        if radio <= 20:
            creciendo = True

    ventana.fill(BLANCO)
    
    # Dibuja circulo pulsante
    pygame.draw.circle(ventana, MORADO, (circulo_x, circulo_y), int(radio))
    
    pygame.display.flip()
    reloj.tick(60)