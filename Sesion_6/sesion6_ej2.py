import pygame
import sys
import random

pygame.init()

ancho, alto = 1000, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Recolección de objetos")

BLANCO = (255, 255, 255)
MORADO = (129, 0, 129)
NEGRO = (0, 0, 0)

# Jugador
jugador_rect = pygame.Rect(100, 100, 50, 50)

# Lista de objetos (círculos)
objetos = []
contador = 0

# Velocidad del jugador
velocidad = 5

# Fuente para el contador
fuente = pygame.font.Font(None, 36)

# Función para crear nuevo objeto
def crear_objeto():
    radio = random.randint(10, 30)
    x = random.randint(radio, ancho - radio)
    y = random.randint(radio, alto - radio)
    return {'rect': pygame.Rect(x - radio, y - radio, radio * 2, radio * 2), 'radio': radio}

# Crear primer objeto
objetos.append(crear_objeto())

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
    
    # Mantener al jugador dentro de la pantalla
    jugador_rect.clamp_ip(pygame.Rect(0, 0, ancho, alto))
    
    # Detectar colisiones con objetos
    for objeto in objetos[:]:
        if jugador_rect.colliderect(objeto['rect']):
            objetos.remove(objeto)
            objetos.append(crear_objeto())
            contador += 1
    
    ventana.fill(BLANCO)
    
    # Dibujar objetos
    for objeto in objetos:
        pygame.draw.circle(ventana, NEGRO, objeto['rect'].center, objeto['radio'])
    
    # Dibujar jugador
    pygame.draw.rect(ventana, MORADO, jugador_rect)
    
    # Mostrar contador
    texto = fuente.render(f"Objetos recogidos: {contador}", True, (0, 0, 0))
    ventana.blit(texto, (10, 10))
    
    pygame.display.flip()
    reloj.tick(60)