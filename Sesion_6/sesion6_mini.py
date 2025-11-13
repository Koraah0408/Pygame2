import pygame
import sys
import random

pygame.init()

ancho, alto = 1000, 800
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Chango Recolector")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)

# Cargar imágenes (asumiendo que ya existen)
chango_img = pygame.image.load("Sesion_6/monkey.png")
moneda_img = pygame.image.load("Sesion_6/banana.png")
obstaculo_img = pygame.image.load("Sesion_6/coconut.png")

# Redimensionar imágenes si es necesario
chango_img = pygame.transform.scale(chango_img, (80, 80))
moneda_img = pygame.transform.scale(moneda_img, (40, 40))
obstaculo_img = pygame.transform.scale(obstaculo_img, (50, 50))

# Jugador (Chango)
chango_rect = chango_img.get_rect()
chango_rect.centerx = ancho // 2
chango_rect.bottom = alto - 20

# Listas para monedas y obstáculos
monedas = []
obstaculos = []

# Velocidades
velocidad_chango = 8
velocidad_caida_monedas = 5
velocidad_caida_obstaculos = 6

# Puntos
puntos = 0

# Estado del juego
juego_activo = True

# Fuente para el contador
fuente = pygame.font.Font(None, 48)
fuente_grande = pygame.font.Font(None, 72)

# Tiempo
tiempo_ultima_moneda = 0
tiempo_ultimo_obstaculo = 0
intervalo_monedas = 1000  # 1 segundo
intervalo_obstaculos = 1500  # 1.5 segundos

reloj = pygame.time.Clock()

def crear_moneda():
    x = random.randint(40, ancho - 40)
    return {'rect': pygame.Rect(x, -40, 40, 40), 'img': moneda_img}

def crear_obstaculo():
    x = random.randint(50, ancho - 50)
    return {'rect': pygame.Rect(x, -50, 50, 50), 'img': obstaculo_img}

def reiniciar_juego():
    global chango_rect, monedas, obstaculos, puntos, juego_activo
    global tiempo_ultima_moneda, tiempo_ultimo_obstaculo
    
    chango_rect.centerx = ancho // 2
    chango_rect.bottom = alto - 20
    monedas = []
    obstaculos = []
    puntos = 0
    juego_activo = True
    tiempo_ultima_moneda = pygame.time.get_ticks()
    tiempo_ultimo_obstaculo = pygame.time.get_ticks()

# Inicializar juego
reiniciar_juego()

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
        # Movimiento del chango (solo izquierda-derecha)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            chango_rect.x -= velocidad_chango
        if teclas[pygame.K_RIGHT]:
            chango_rect.x += velocidad_chango
        
        # Mantener al chango dentro de la pantalla
        if chango_rect.left < 0:
            chango_rect.left = 0
        if chango_rect.right > ancho:
            chango_rect.right = ancho
        
        # Crear nuevas monedas
        if tiempo_actual - tiempo_ultima_moneda > intervalo_monedas:
            monedas.append(crear_moneda())
            tiempo_ultima_moneda = tiempo_actual
        
        # Crear nuevos obstáculos
        if tiempo_actual - tiempo_ultimo_obstaculo > intervalo_obstaculos:
            obstaculos.append(crear_obstaculo())
            tiempo_ultimo_obstaculo = tiempo_actual
        
        # Mover monedas hacia abajo
        for moneda in monedas[:]:
            moneda['rect'].y += velocidad_caida_monedas
            
            # Detectar colisión con chango
            if chango_rect.colliderect(moneda['rect']):
                monedas.remove(moneda)
                puntos += 1
                print(f"Puntos: {puntos}")  # También muestra en terminal
            
            # Eliminar monedas que salen de la pantalla
            elif moneda['rect'].top > alto:
                monedas.remove(moneda)
        
        # Mover obstáculos hacia abajo
        for obstaculo in obstaculos[:]:
            obstaculo['rect'].y += velocidad_caida_obstaculos
            
            # Detectar colisión con chango
            if chango_rect.colliderect(obstaculo['rect']):
                print(f"¡Game Over! Puntos finales: {puntos}")
                juego_activo = False
            
            # Eliminar obstáculos que salen de la pantalla
            elif obstaculo['rect'].top > alto:
                obstaculos.remove(obstaculo)
    
    # Dibujar todo
    ventana.fill(BLANCO)
    
    if juego_activo:
        # Dibujar monedas
        for moneda in monedas:
            ventana.blit(moneda['img'], moneda['rect'])
        
        # Dibujar obstáculos
        for obstaculo in obstaculos:
            ventana.blit(obstaculo['img'], obstaculo['rect'])
        
        # Dibujar chango
        ventana.blit(chango_img, chango_rect)
        
        # Mostrar contador de puntos en pantalla
        texto_puntos = fuente.render(f"Puntos: {puntos}", True, NEGRO)
        ventana.blit(texto_puntos, (10, 10))
    else:
        # Mostrar pantalla de game over
        texto_gameover = fuente_grande.render("¡GAME OVER!", True, ROJO)
        texto_puntos_final = fuente.render(f"Puntos finales: {puntos}", True, NEGRO)
        texto_reiniciar = fuente.render("Presiona R para reiniciar", True, NEGRO)
        
        ventana.blit(texto_gameover, (ancho // 2 - 150, alto // 2 - 60))
        ventana.blit(texto_puntos_final, (ancho // 2 - 100, alto // 2))
        ventana.blit(texto_reiniciar, (ancho // 2 - 140, alto // 2 + 60))
    
    pygame.display.flip()
    reloj.tick(60)