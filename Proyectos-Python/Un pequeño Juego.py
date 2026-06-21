import pygame
import random
import sys

# 1. Inicializar Pygame y el Mezclador de Audio
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\jose leonardo\Documents\pyton\juegocarro\sound/musica.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.1)

# Configuraciones de pantalla
ANCHO, ALTO = 400, 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Carrera de Esquivar")

# Colores
GRIS, GRIS_CLARO, ROJO, AMARILLO = (50, 50, 50), (255, 255, 255), (200, 0, 0), (255, 255, 0)

# Variables del Jugador
jugador_ancho, jugador_alto = 70, 80
jugador_x, jugador_y = 175, 500
velocidad_jugador = 6

# Variables de Enemigos
carriles = [25, 125, 225, 325]
enemigos = []
velocidad_enemigos = 8
puntos = 0
desplazamiento_carretera = 0 

fuente = pygame.font.SysFont("Arial", 30)

# --- CONFIGURACIÓN DE SONIDOS (Nombres y Extensiones corregidos) 
try:
    # Usamos los nombres exactos de tus archivos subidos
    sonido_adelantar = pygame.mixer.Sound(r"C:\Users\jose leonardo\Documents\pyton\juegocarro\sound/adelantarr.wav")
    sonido_choque = pygame.mixer.Sound(r"C:\Users\jose leonardo\Documents\pyton\juegocarro\sound/choque.wav")  
    sonido_adelantar.set_volume(0.6) 
    sonido_choque.set_volume(1.0)    

except :    
    sonido_adelantar = None
    sonido_choque = None
    print("Error: No se encontraron los archivos .mp3 en la carpeta")



def dibujar_carretera(offset):
    VENTANA.fill(GRIS)
    for x in range(100, 400, 100):
        for y in range(-100, ALTO, 50):
            pygame.draw.line(VENTANA, GRIS_CLARO, (x, y + offset), (x, y + 30 + offset), 5)

reloj = pygame.time.Clock()
jugando = True
pygame.mixer.music.load(r"C:\Users\jose leonardo\Documents\pyton\juegocarro\sound/musica.mp3")
pygame.mixer.music.play(-1)

# --- BUCLE PRINCIPAL ---
while jugando:
    desplazamiento_carretera += velocidad_enemigos
    if desplazamiento_carretera >= 50:
        desplazamiento_carretera = 0
    
    dibujar_carretera(desplazamiento_carretera)
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Controles
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and jugador_x > 0: jugador_x -= velocidad_jugador
    if teclas[pygame.K_RIGHT] and jugador_x < ANCHO - jugador_ancho: jugador_x += velocidad_jugador

    # Generar Enemigos
    if random.randint(1, 40) == 1:
        lanza = random.choice(carriles)
        enemigos.append([pygame.Rect(lanza, -100, jugador_ancho, jugador_alto), False])

    # Dibujar Jugador
    carro_jugador = pygame.Rect(jugador_x, jugador_y, jugador_ancho, jugador_alto)
    pygame.draw.rect(VENTANA, ROJO, carro_jugador, border_radius=5)

    # Mover Enemigos y Colisiones
    for item in enemigos[:]:
        rect_en = item[0]
        rect_en.y += velocidad_enemigos
        pygame.draw.rect(VENTANA, GRIS_CLARO, rect_en, border_radius=5)

        # LÓGICA DE CHOQUE
        if carro_jugador.colliderect(rect_en):
            if sonido_choque:
                sonido_choque.play()
                pygame.mixer.music.stop()
                pygame.time.delay(500)
            jugando = False 

        # LÓGICA DE ADELANTAR (PUNTOS)
        if not item[1] and rect_en.y > jugador_y:
            puntos += 10
            item[1] = True
            if sonido_adelantar:
                sonido_adelantar.play()

        if rect_en.y > ALTO: enemigos.remove(item)

    # Interfaz
    texto = fuente.render(f"PUNTOS: {puntos}", True, AMARILLO)
    VENTANA.blit(texto, (10, 10))
    
    pygame.display.update()
    reloj.tick(60)

print(f"Juego Terminado. Puntos: {puntos}")
pygame.quit()