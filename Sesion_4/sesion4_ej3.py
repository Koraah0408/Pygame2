import pygame
import sys

pygame.init()

ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Simulacion de gravedad")

BLANCO = (255, 255, 255)
MORADO = (128, 0, 128)

# Circulo con gravedad
radio = 50
circulo_x = ancho // 2
circulo_y = 100
velocidad_y = 0
gravedad = 0.5
rebote_energia = 0.8  # Pierde 20% de energia en cada rebote

# Configurar FPS
reloj = pygame.time.Clock()

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Aplicar gravedad
    velocidad_y += gravedad
    circulo_y += velocidad_y

    # Rebote en el suelo con perdida de energia
    if circulo_y + radio > alto:
        circulo_y = alto - radio
        velocidad_y = -velocidad_y * rebote_energia
        
        # Detener cuando la velocidad es muy pequeña
        if abs(velocidad_y) < 1:
            velocidad_y = 0

    ventana.fill(BLANCO)
    
    # Dibuja circulo
    pygame.draw.circle(ventana, MORADO, (int(circulo_x), int(circulo_y)), radio)
    
    # Dibuja suelo
    pygame.draw.line(ventana, (0, 0, 0), (0, alto), (ancho, alto), 2)
    
    pygame.display.flip()
    reloj.tick(60)