import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Sprites with Custom Colour Event")

WHITE = (255, 255, 255)

CHANGE_COLOUR_EVENT = pygame.USEREVENT + 1


class ColourSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.image = pygame.Surface((80, 80))
        self.colour = colour
        self.image.fill(self.colour)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def change_colour(self):
        self.colour = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        self.image.fill(self.colour)


sprite1 = ColourSprite(150, 160, (255, 0, 0))
sprite2 = ColourSprite(350, 160, (0, 0, 255))

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

running = True
clock = pygame.time.Clock()

while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pygame.event.post(pygame.event.Event(CHANGE_COLOUR_EVENT))

        if event.type == CHANGE_COLOUR_EVENT:
            sprite1.change_colour()
            sprite2.change_colour()

    all_sprites.draw(screen)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
