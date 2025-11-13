import pygame
import sys

pygame.init()

ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Rebote con velocidad")

BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)

# Circulo
radio = 30
circulo_x = ancho // 2
circulo_y = alto // 2
velocidad_x = 3
velocidad_y = 2

# Configurar FPS
reloj = pygame.time.Clock()

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Actualizar posicion
    circulo_x += velocidad_x
    circulo_y += velocidad_y

    # Rebote en los bordes con aceleracion
    if circulo_x - radio < 0 or circulo_x + radio > ancho:
        velocidad_x = -velocidad_x * 1.1  # Aumenta velocidad en 10%
    if circulo_y - radio < 0 or circulo_y + radio > alto:
        velocidad_y = -velocidad_y * 1.1  # Aumenta velocidad en 10%

    ventana.fill(BLANCO)
    
    # Dibuja circulo
    pygame.draw.circle(ventana, AZUL, (int(circulo_x), int(circulo_y)), radio)
    
    pygame.display.flip()
    reloj.tick(60)  # Mantener 60 FPS