import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode ((WIDTH, HEIGHT))
pygame.display.set_caption("EMMA - Bouncing Logo")

clock = pygame.time.Clock()

# Create "EMMA" logo
def create_emma_logo(color):
    font = pygame.font.SysFont("impact", 140, bold= True)
    text = font.render("EMMA", True, color)
    outline = font.render("EMMA", True, (0,0,0,))
    logo = pygame.Surface((text.get_width() + 20, text.get_height() +20), pygame.SRCALPHA)

    for dx in [-6, -3, 0, 3, 6]:
        for dy in [-6, -3, 0, 3, 6]:
            if dx != 0 or dy != 0:
                logo.blit(outline, (dx + 10, dy +10))
    logo.blit(text, (10,10))
    return logo

x = 200
y = 200
vx = 5
vy = 4

colors = [(255,0,0), (0,255,0), (0,0,255), (255,255,0), (255,0,255), (0,255,255), (255,100,0)]
current_color = random.choice(colors)
logo = create_emma_logo(current_color)
rect = logo.get_rect(topleft=(x, y))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x += vx
    y += vy

#corner collisions
    corner_hit = False
    if x <= 0 or x + rect.width >= WIDTH:
        vx = -vx
        x = max(0, min(x, WIDTH - rect.width))
        corner_hit = True
    if y <= 0 or y + rect.height >= HEIGHT:
        vy = -vy
        y = max(0, min(y, HEIGHT - rect.height))
        corner_hit = True

#when corner is hit, change color
    if corner_hit:
        current_color = random.choice(colors)
        logo = create_emma_logo(current_color)
        print("CORNER HIT!!!")

    screen.fill((0,0,0))
    screen.blit(logo, (x, y))

    pygame.display.flip()
    clock.tick(60)


pygame.quit()
sys.exit()
