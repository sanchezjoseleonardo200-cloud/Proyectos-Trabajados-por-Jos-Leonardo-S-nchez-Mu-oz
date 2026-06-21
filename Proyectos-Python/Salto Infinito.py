import pygame
import random
import sys

# --- CONFIGURACIÓN ---
ANCHO, ALTO = 400, 600
FPS = 60
GRAVEDAD = 0.75
FUERZA_SALTO = -16

# Colores Espaciales
NEGRO_ESPACIO = (5, 5, 15)
ESTRELLA = (255, 255, 255)
AZUL_NEON = (0, 255, 255)
ROJO_PELIGRO = (255, 80, 80)
VERDE_SALTO = (80, 255, 80)

pygame.init()
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Space Jump 2D")
reloj = pygame.time.Clock()

# --- CLASES ---

class FondoEstrellas:
    def __init__(self):
        # Creamos 100 estrellas en posiciones aleatorias
        self.estrellas = [[random.randint(0, ANCHO), random.randint(0, ALTO)] for _ in range(100)]

    def mover_y_dibujar(self, superficie, desplazamiento):
        for e in self.estrellas:
            # Las estrellas se mueven más lento (Parallax)
            e[1] += desplazamiento * 0.3 
            if e[1] > ALTO:
                e[1] = 0
                e[0] = random.randint(0, ANCHO)
            pygame.draw.circle(superficie, ESTRELLA, (int(e[0]), int(e[1])), 1)

class Bolita:
    def __init__(self):
        self.rect = pygame.Rect(ANCHO // 2, ALTO - 100, 24, 24)
        self.vel_y = 0
        self.puntos = 0

    def mover(self):
        self.vel_y += GRAVEDAD
        self.rect.y += self.vel_y

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]: self.rect.x -= 8
        if teclas[pygame.K_RIGHT]: self.rect.x += 8

        if self.rect.left > ANCHO: self.rect.right = 0
        if self.rect.right < 0: self.rect.left = ANCHO

    def saltar(self):
        self.vel_y = FUERZA_SALTO

class Plataforma:
    def __init__(self, x, y, ancho, es_obstaculo=False):
        self.rect = pygame.Rect(x, y, ancho, 12)
        self.es_obstaculo = es_obstaculo

    def dibujar(self, superficie):
        color = ROJO_PELIGRO if self.es_obstaculo else VERDE_SALTO
        pygame.draw.rect(superficie, color, self.rect, border_radius=5)

# --- FUNCIÓN PRINCIPAL ---

def jugar():
    bola = Bolita()
    fondo = FondoEstrellas()
    plataformas = [Plataforma(0, ALTO - 20, ANCHO)] # Suelo inicial
    
    # Generar plataformas iniciales más juntas
    for i in range(1, 12):
        y = ALTO - (i * 60)
        plataformas.append(Plataforma(random.randint(0, ANCHO-80), y, 80))

    puntuacion = 0
    fuente = pygame.font.SysFont("Consolas", 28, bold=True)
    desplazamiento_camara = 0

    while True:
        ventana.fill(NEGRO_ESPACIO)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Dibujar fondo antes que nada
        fondo.mover_y_dibujar(ventana, desplazamiento_camara)
        desplazamiento_camara = 0 # Resetear para el siguiente frame

        bola.mover()

        # Lógica de Salto y Colisión
        if bola.vel_y > 0:
            for p in plataformas:
                if bola.rect.colliderect(p.rect):
                    if p.es_obstaculo: return # Fin del juego
                    bola.rect.bottom = p.rect.top
                    bola.saltar()

        # Cámara (cuando la bola sube del centro)
        if bola.rect.y < ALTO // 2:
            desplazamiento_camara = abs(bola.vel_y)
            bola.rect.y += desplazamiento_camara
            puntuacion += 1
            for p in plataformas:
                p.rect.y += desplazamiento_camara

        # Limpiar y regenerar plataformas
        for p in plataformas[:]:
            if p.rect.y > ALTO:
                plataformas.remove(p)
                # Dificultad: el ancho de la plataforma baja con los puntos
                ancho_p = max(40, 80 - (puntuacion // 200))
                nueva_y = min([plat.rect.y for plat in plataformas]) - random.randint(70, 90)
                malo = random.random() < 0.15
                plataformas.append(Plataforma(random.randint(0, ANCHO-ancho_p), nueva_y, ancho_p, malo))

        # Dibujar elementos
        for p in plataformas:
            p.dibujar(ventana)
        
        # Bolita con brillo neón
        pygame.draw.circle(ventana, AZUL_NEON, bola.rect.center, 12)
        
        # Marcador
        texto = fuente.render(f"SCORE: {puntuacion}", True, AZUL_NEON)
        ventana.blit(texto, (15, 15))

        if bola.rect.y > ALTO: return 

        pygame.display.flip()
        reloj.tick(FPS)

if __name__ == "__main__":
    while True: jugar()