import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader")

x, y = 400, 300
vel = 10
clock = pygame.time.Clock()

enemigos = []
for i in range(5):
    enemigos.append([100 + i*120, 50])
enemy_vel = 2

balas = []  # ← NUEVO

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > 0:
        x -= vel
    if keys[pygame.K_RIGHT] and x < WIDTH - 50:
        x += vel
    if keys[pygame.K_UP] and y > 0:
        y -= vel
    if keys[pygame.K_DOWN] and y < HEIGHT - 50:
        y += vel
    
    # ← DISPAROS NUEVOS
    if keys[pygame.K_SPACE]:
        balas.append([x + 22, y - 10])
    
    # Mover enemigos
    for enemigo in enemigos:
        enemigo[1] += enemy_vel
        if enemigo[1] > HEIGHT:
            enemigo[1] = 0

    # ← BALAS NUEVAS
    for bala in balas[:]:
        bala[1] -= 8
        if bala[1] < 0:
            balas.remove(bala)

    window.fill((0, 0, 0))
    
    # Dibujar enemigos
    for enemigo in enemigos:
        pygame.draw.rect(window, (0, 255, 0), (enemigo[0], enemigo[1], 40, 40))
    
    # Dibujar balas
    for bala in balas:
        pygame.draw.rect(window, (255, 255, 0), (bala[0], bala[1], 10, 5))
    

    # Colisiones
    for bala in balas[:]:
        for enemigo in enemigos [:]:
            if bala[0] > enemigo[0] and bala[0] < enemigo[0] + 40 and bala[1] > enemigo[1] and bala[1] < enemigo[1] + 40:
                balas.remove(bala)
                enemigos.remove(enemigo)

    # Nave
    pygame.draw.rect(window, (255, 0, 0), (x, y, 50, 50))
    
    pygame.display.update()
    clock.tick(60)
