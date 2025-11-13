import pygame
import sys
import random

pygame.init()

ancho, alto = 1000, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Evitar obstáculos")

BLANCO = (255, 255, 255)
MORADO = (128, 0, 128)
NEGRO = (0, 0, 0)

# Jugador
jugador_rect = pygame.Rect(ancho // 2, alto - 100, 40, 40)

# Lista de obstáculos
obstaculos = []
velocidad_obstaculos = 3

# Tiempo entre creación de obstáculos
tiempo_ultimo_obstaculo = 0
intervalo_obstaculos = 350  # milisegundos

# Velocidad del jugador
velocidad = 6

# Estado del juego
juego_activo = True

# Fuente
fuente = pygame.font.Font(None, 36)

# Función para crear nuevo obstáculo
def crear_obstaculo():
    radio = random.randint(15, 35)
    x = random.randint(radio, ancho - radio)
    return {'rect': pygame.Rect(x - radio, -radio * 2, radio * 2, radio * 2), 
            'radio': radio, 
            'velocidad_x': random.choice([-2, -1, 1, 2])}

# Función para reiniciar el juego
def reiniciar_juego():
    global jugador_rect, obstaculos, juego_activo
    jugador_rect = pygame.Rect(ancho // 2, alto - 100, 40, 40)
    obstaculos = []
    juego_activo = True

reloj = pygame.time.Clock()
tiempo_actual = pygame.time.get_ticks()

while True:
    tiempo_actual = pygame.time.get_ticks()
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r and not juego_activo:
                reiniciar_juego()

    if juego_activo:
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
        
        # Mantener al jugador dentro de la pantalla
        jugador_rect.clamp_ip(pygame.Rect(0, 0, ancho, alto))
        
        # Crear nuevos obstáculos
        if tiempo_actual - tiempo_ultimo_obstaculo > intervalo_obstaculos:
            obstaculos.append(crear_obstaculo())
            tiempo_ultimo_obstaculo = tiempo_actual
        
        # Mover obstáculos
        for obstaculo in obstaculos[:]:
            obstaculo['rect'].y += velocidad_obstaculos
            obstaculo['rect'].x += obstaculo['velocidad_x']
            
            # Rebotar en los bordes horizontales
            if obstaculo['rect'].left <= 0 or obstaculo['rect'].right >= ancho:
                obstaculo['velocidad_x'] *= -1
            
            # Eliminar obstáculos que salen de la pantalla
            if obstaculo['rect'].top > alto:
                obstaculos.remove(obstaculo)
            
            # Detectar colisiones
            if jugador_rect.colliderect(obstaculo['rect']):
                juego_activo = False
    
    ventana.fill(BLANCO)
    
    # Dibujar obstáculos
    for obstaculo in obstaculos:
        pygame.draw.circle(ventana, NEGRO, obstaculo['rect'].center, obstaculo['radio'])
    
    # Dibujar jugador
    pygame.draw.rect(ventana, MORADO, jugador_rect)
    
    if not juego_activo:
        # Mostrar mensaje de game over
        texto_gameover = fuente.render("Presiona R para reiniciar", True, NEGRO)
        ventana.blit(texto_gameover, (ancho // 2 - 180, alto // 2))
    
    pygame.display.flip()
    reloj.tick(60)