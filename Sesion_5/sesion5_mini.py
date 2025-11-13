import pygame
import sys
import math

pygame.init()

# Configuración de la ventana
ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Personaje que Mira al Ratón")

# Colores
MARRON = (139, 69, 19)

# Cargar imagen del personaje
personaje_original = pygame.image.load("Sesion_5/queen.png").convert_alpha()
personaje_original = pygame.transform.scale(personaje_original, (80, 80))

# Posición del personaje 
personaje_x, personaje_y = ancho // 2, alto // 2
velocidad = 5

# Bucle principal
reloj = pygame.time.Clock()
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Obtener posición del ratón
    raton_x, raton_y = pygame.mouse.get_pos()
    
    # Calcular ángulo hacia el ratón
    dx = raton_x - personaje_x
    dy = raton_y - personaje_y
    angulo = math.degrees(math.atan2(-dy, dx)) - 90
    
    # Rotar personaje hacia el ratón
    personaje_rotado = pygame.transform.rotate(personaje_original, angulo)
    personaje_rect = personaje_rotado.get_rect(center=(personaje_x, personaje_y))

    # Movimiento con teclado
    teclas = pygame.key.get_pressed()
    
    if teclas[pygame.K_w] or teclas[pygame.K_UP]:
        personaje_y -= velocidad
    if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
        personaje_y += velocidad
    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        personaje_x -= velocidad
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        personaje_x += velocidad

    # Mantener dentro de los límites de la pantalla
    personaje_x = max(40, min(personaje_x, ancho - 40))
    personaje_y = max(40, min(personaje_y, alto - 40))

    # Dibujar
    ventana.fill(MARRON)
    
    # Dibujar personaje
    ventana.blit(personaje_rotado, personaje_rect)

    pygame.display.flip()
    reloj.tick(60)
