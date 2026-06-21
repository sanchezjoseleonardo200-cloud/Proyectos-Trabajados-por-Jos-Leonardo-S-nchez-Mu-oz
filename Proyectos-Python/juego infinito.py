import pygame
import random
import sys

# --- CONFIGURACIÓN ---
ANCHO, ALTO = 400, 600
FPS = 60
GRAVEDAD = 0.8
FUERZA_SALTO = -18

# Colores
NEGRO_ESPACIO = (10, 10, 20)
CIAN = (0, 255, 255)    # Plataforma normal
ROJO = (255, 50, 50)    # Obstáculo mortal
BLANCO = (255, 255, 255)

pygame.init()
pygame.mixer.music.load("sound/run.mp3")
pygame.mixer.music.play(-1)

ventana = pygame.display.set_mode((ANCHO, ALTO))
reloj = pygame.time.Clock()

class Plataforma:
    def __init__(self, x, y, ancho, es_obstaculo=False):
        self.rect = pygame.Rect(x, y, ancho, 12)
        self.es_obstaculo = es_obstaculo

    def dibujar(self, surf):
        color = ROJO if self.es_obstaculo else CIAN
        pygame.draw.rect(surf, color, self.rect, border_radius=6)

class Bolita:
    def __init__(self):
        self.rect = pygame.Rect(ANCHO // 2, ALTO - 100, 24, 24)
        self.vel_y = 0

    def mover(self):
        self.vel_y += GRAVEDAD
        self.rect.y += self.vel_y
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]: self.rect.x -= 8
        if teclas[pygame.K_RIGHT]: self.rect.x += 8
        if self.rect.left > ANCHO: self.rect.right = 0
        if self.rect.right < 0: self.rect.left = ANCHO

def jugar():
    bola = Bolita()
    puntos = 0
    # Variable para evitar obstáculos seguidos
    ultimo_fue_obstaculo = False 
    
    # Plataformas iniciales (todas seguras)
    plataformas = [Plataforma(0, ALTO - 20, ANCHO)]
    for i in range(1, 10):
        y = ALTO - (i * 80)
        plataformas.append(Plataforma(random.randint(0, ANCHO-80), y, 80, False))

    fuente = pygame.font.SysFont("Consolas", 30, bold=True)

    while True:
        ventana.fill(NEGRO_ESPACIO)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()

        bola.mover()

        # Colisiones
        if bola.vel_y > 0:
            for p in plataformas:
                if bola.rect.colliderect(p.rect):
                    if p.es_obstaculo: return int(puntos) # Fin si toca rojo
                    bola.rect.bottom = p.rect.top
                    bola.vel_y = FUERZA_SALTO

        # Cámara
        if bola.rect.y < ALTO // 2:
            diff = ALTO // 2 - bola.rect.y
            bola.rect.y = ALTO // 2
            puntos += diff // 5
            for p in plataformas: p.rect.y += diff

        # --- GENERACIÓN INTELIGENTE DE PLATAFORMAS ---
        for p in plataformas[:]:
            if p.rect.y > ALTO:
                plataformas.remove(p)
                
                # Lógica: ¿Debe ser obstáculo?
                # Solo puede ser rojo si el anterior fue verde
                if not ultimo_fue_obstaculo and random.random() < 0.35: # 35% de probabilidad
                    es_malo = True
                    ultimo_fue_obstaculo = True
                else:
                    es_malo = False
                    ultimo_fue_obstaculo = False

                nueva_y = min([plat.rect.y for plat in plataformas]) - 80
                plataformas.append(Plataforma(random.randint(0, ANCHO-80), nueva_y, 80, es_malo))

        # Dibujar
        for p in plataformas: p.dibujar(ventana)
        pygame.draw.ellipse(ventana, BLANCO, bola.rect)
        
        texto = fuente.render(f"SCORE: {int(puntos)}", True, BLANCO)
        ventana.blit(texto, (20, 20))

        if bola.rect.top > ALTO: return int(puntos)

        pygame.display.flip()
        reloj.tick(FPS)

if __name__ == "__main__":
    while True:
        jugar()