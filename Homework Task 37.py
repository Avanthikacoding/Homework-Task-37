import pygame
import random
pygame.init()

width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Sprite Colour Change Event")

class Box(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 100))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
    def change_color(self):
        self.image.fill((random.randint(0,255), random.randint(0,255), random.randint(0,255)))

sprite1 = Box((255, 0, 0), 200, 200)
sprite2 = Box((0, 0, 255), 400, 200)

all_sprites = pygame.sprite.Group(sprite1, sprite2)

CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == CHANGE_COLOR:
            sprite1.change_color()
            sprite2.change_color()
    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
