import pygame
import sys

pygame.init()

ancho, alto = 1000, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Ajuste de tamaño dinamico")

BLANCO = (255, 255, 255)

# Cargar imagen
imagen_original = pygame.image.load("Sesion_5/eevee.png")
imagen_rect = imagen_original.get_rect()
imagen_rect.center = (ancho // 2, alto // 2)

# Escala inicial
escala = 1.0
factor_escala = 0.1

# Configurar FPS
reloj = pygame.time.Clock()

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    
    # Ajustar escala con + y -
    if teclas[pygame.K_PLUS] or teclas[pygame.K_KP_PLUS]:
        escala += factor_escala
    if teclas[pygame.K_MINUS] or teclas[pygame.K_KP_MINUS]:
        escala -= factor_escala
        if escala < 0.1:  # Limite minimo
            escala = 0.1

    # Escalar imagen manteniendo proporciones
    nuevo_ancho = int(imagen_original.get_width() * escala)
    nuevo_alto = int(imagen_original.get_height() * escala)
    imagen_escalada = pygame.transform.scale(imagen_original, (nuevo_ancho, nuevo_alto))
    
    ventana.fill(BLANCO)
    
    # Dibuja imagen escalada
    rect_escalado = imagen_escalada.get_rect()
    rect_escalado.center = imagen_rect.center
    ventana.blit(imagen_escalada, rect_escalado)
    
    pygame.display.flip()
    reloj.tick(60)