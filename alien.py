import pygame
from pygame.sprite import Sprite
import random


class Alien(Sprite):

    # Uzaylı türleri: (renk, puan_çarpanı, boyut)
    ALIEN_TYPES = {
        'normal':  {'color': (0, 220, 100),  'multiplier': 1,   'size': (40, 36)},
        'fast':    {'color': (255, 180, 0),   'multiplier': 2,   'size': (36, 32)},
        'tough':   {'color': (200, 50, 255),  'multiplier': 3,   'size': (44, 40)},
    }

    def __init__(self, ai_game, alien_type='normal'):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.alien_type = alien_type

        type_data = self.ALIEN_TYPES[alien_type]
        self.color = type_data['color']
        self.point_multiplier = type_data['multiplier']
        self.size = type_data['size']

        try:
            raw = pygame.image.load('images/alien.bmp')
            self.image = pygame.transform.scale(raw, self.size)
            tint = pygame.Surface(self.size)
            tint.fill(self.color)
            self.image.blit(tint, (0, 0), special_flags=pygame.BLEND_MULT)
        except FileNotFoundError:
            self.image = self._draw_alien()

        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

        self._anim_counter = random.randint(0, 60)

    def _draw_alien(self):
        w, h = self.size
        surface = pygame.Surface((w, h), pygame.SRCALPHA)

        if self.alien_type == 'normal':
            pygame.draw.ellipse(surface, self.color, (4, 8, w - 8, h - 14))
            pygame.draw.circle(surface, (0, 0, 0), (w // 2 - 7, h // 2), 5)
            pygame.draw.circle(surface, (0, 0, 0), (w // 2 + 7, h // 2), 5)
            pygame.draw.circle(surface, (255, 255, 255), (w // 2 - 6, h // 2 - 1), 2)
            pygame.draw.circle(surface, (255, 255, 255), (w // 2 + 8, h // 2 - 1), 2)
            pygame.draw.line(surface, self.color, (w // 2 - 8, 8), (w // 2 - 12, 0), 2)
            pygame.draw.line(surface, self.color, (w // 2 + 8, 8), (w // 2 + 12, 0), 2)

            for i in range(3):
                x_pos = 6 + i * (w - 12) // 2
                pygame.draw.line(surface, self.color, (x_pos, h - 6), (x_pos - 4, h), 2)
                pygame.draw.line(surface, self.color, (w - 6 - i * (w - 12) // 2, h - 6),
                                 (w - 2 - i * (w - 12) // 2, h), 2)

        elif self.alien_type == 'fast':
            pygame.draw.polygon(surface, self.color,
                                [(w // 2, 2), (w - 4, h - 8), (w // 2, h - 4), (4, h - 8)])
            pygame.draw.circle(surface, (255, 255, 100), (w // 2, h // 2 - 2), 5)
            pygame.draw.circle(surface, (255, 50, 50), (w // 2, h // 2 - 2), 2)

        elif self.alien_type == 'tough':
            pygame.draw.rect(surface, self.color, (4, 4, w - 8, h - 8), border_radius=6)
            pygame.draw.rect(surface, (180, 30, 220), (8, 8, w - 16, h - 16), border_radius=4)
            pygame.draw.circle(surface, (255, 220, 220), (w // 2, h // 2 - 2), 7)
            pygame.draw.circle(surface, self.color, (w // 2 - 4, h // 2), 3)
            pygame.draw.circle(surface, self.color, (w // 2 + 4, h // 2), 3)

        return surface

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

        self._anim_counter += 1
        if self._anim_counter % 30 == 0:
            self.rect.y += 1
        elif self._anim_counter % 30 == 15:
            self.rect.y -= 1

    def get_points(self):
        return self.settings.alien_points * self.point_multiplier
