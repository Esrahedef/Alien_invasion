import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Mermiyi (0,0) konumunda oluştur, ardından doğru konuma taşı
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        
        inner_rect = pygame.Rect(
            self.rect.x + 1, self.rect.y + 1,
            self.settings.bullet_width - 2, self.settings.bullet_height - 2
        )
        pygame.draw.rect(self.screen, self.color, self.rect, border_radius=2)
        pygame.draw.rect(self.screen, (200, 255, 240), inner_rect, border_radius=1)
