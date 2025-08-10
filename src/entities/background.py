import pygame
import settings

class Background:
    def __init__(self, image_path):
        raw = pygame.image.load(image_path).convert()
        # resize to fill the screen
        self.image = pygame.transform.scale(
            raw, (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )

    def draw(self, surface):
        surface.blit(self.image, (0, 0))
