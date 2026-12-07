import pygame
from pygame.sprite import Sprite


class Ship(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        try:
            self.image = pygame.image.load('images/ship.bmp')
            self.image = pygame.transform.scale(self.image, (50, 60))
        except FileNotFoundError:
            self.image = self._draw_ship()

        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 10  

        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def _draw_ship(self):
        surface = pygame.Surface((50, 60), pygame.SRCALPHA)
        pygame.draw.polygon(surface, (0, 200, 255), [(25, 0), (0, 45), (50, 45)])
        pygame.draw.rect(surface, (0, 150, 200), (10, 35, 30, 25))
        pygame.draw.polygon(surface, (255, 100, 0), [(18, 58), (25, 48), (32, 58)])
        return surface

    def update(self):
        
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 10
        self.x = float(self.rect.x)

    def draw_ship(self):
        self.screen.blit(self.image, self.rect)
