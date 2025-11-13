import pygame
import sys

pygame.init()

ancho, alto = 800, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Sprite animado")

BLANCO = (255, 255, 255)

# Cargar hoja de sprites
hoja_sprites = pygame.image.load("Sesion_5/Fuego.png")

ancho_total = hoja_sprites.get_width()
alto_total = hoja_sprites.get_height()

num_frames = 8
ancho_frame = ancho_total // num_frames - 18 # Ajuste fino para eliminar espacios
alto_frame = alto_total 

# Frames de animacion
frames = []
for i in range(num_frames):
    frame = hoja_sprites.subsurface((i * ancho_frame, 0, ancho_frame, alto_frame))
    frames.append(frame)

# Animacion
frame_actual = 0
tiempo_ultimo_cambio = 0
intervalo_animacion = 100  # ms

sprite_rect = frames[0].get_rect()
sprite_rect.center = (ancho // 2, alto // 2)

# Configurar FPS
reloj = pygame.time.Clock()

# Bucle principal
while True:
    tiempo_actual = pygame.time.get_ticks()
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Cambiar frame cada 100 ms
    if tiempo_actual - tiempo_ultimo_cambio > intervalo_animacion:
        frame_actual = (frame_actual + 1) % len(frames)
        tiempo_ultimo_cambio = tiempo_actual

    ventana.fill(BLANCO)
    
    # Dibuja frame actual
    ventana.blit(frames[frame_actual], sprite_rect)
    
    pygame.display.flip()
    reloj.tick(60)