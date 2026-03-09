import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Configuración de pantalla
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego simple en Pygame")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (200, 0, 0)
AZUL = (0, 0, 200)

# Reloj
clock = pygame.time.Clock()
FPS = 60

# Jugador
jugador_ancho = 50
jugador_alto = 50
jugador_x = ANCHO // 2 - jugador_ancho // 2
jugador_y = ALTO - jugador_alto - 10
jugador_velocidad = 7

# Enemigos
enemigos = []
enemigo_ancho = 40
enemigo_alto = 40
enemigo_velocidad = 5

# Puntuación
puntos = 0
fuente = pygame.font.SysFont(None, 36)

def crear_enemigo():
    x = random.randint(0, ANCHO - enemigo_ancho)
    y = random.randint(-100, -40)
    return pygame.Rect(x, y, enemigo_ancho, enemigo_alto)

def mostrar_texto(texto, x, y):
    superficie = fuente.render(texto, True, BLANCO)
    pantalla.blit(superficie, (x, y))

# Crear enemigos iniciales
for _ in range(5):
    enemigos.append(crear_enemigo())

# Bucle principal
jugando = True
while jugando:
    clock.tick(FPS)
    pantalla.fill(NEGRO)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimiento jugador
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and jugador_x > 0:
        jugador_x -= jugador_velocidad
    if teclas[pygame.K_RIGHT] and jugador_x < ANCHO - jugador_ancho:
        jugador_x += jugador_velocidad

    jugador_rect = pygame.Rect(jugador_x, jugador_y, jugador_ancho, jugador_alto)

    # Enemigos
    for enemigo in enemigos[:]:
        enemigo.y += enemigo_velocidad

        # Si sale de la pantalla
        if enemigo.y > ALTO:
            enemigos.remove(enemigo)
            enemigos.append(crear_enemigo())
            puntos += 1

        # Colisión
        if jugador_rect.colliderect(enemigo):
            jugando = False

        pygame.draw.rect(pantalla, ROJO, enemigo)

    # Dibujar jugador
    pygame.draw.rect(pantalla, AZUL, jugador_rect)

    # Mostrar puntos
    mostrar_texto(f"Puntos: {puntos}", 10, 10)

    pygame.display.flip()

# Pantalla de Game Over
pantalla.fill(NEGRO)
mostrar_texto("GAME OVER", ANCHO // 2 - 100, ALTO // 2 - 20)
mostrar_texto(f"Puntaje final: {puntos}", ANCHO // 2 - 120, ALTO // 2 + 20)
pygame.display.flip()
pygame.time.wait(3000)