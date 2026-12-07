import pygame.font
from pygame.sprite import Group
from ship import Ship


class Scoreboard:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        self.text_color = (220, 220, 255)
        self.accent_color = (0, 255, 180)
        self.font = pygame.font.SysFont('Consolas', 28)
        self.font_small = pygame.font.SysFont('Consolas', 20)
        self.font_large = pygame.font.SysFont('Consolas', 36, bold=True)

        self.new_record_timer = 0

        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f"SKOR: {rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.accent_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 15

    def prep_high_score(self):
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"REKOR: {high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def prep_level(self):
        level_str = f"SEVİYE: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, (255, 200, 50))
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 8

    def prep_ships(self):
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship.image = pygame.transform.scale(ship.image, (30, 36))
            ship.rect = ship.image.get_rect()
            ship.rect.x = 15 + ship_number * 40
            ship.rect.y = 15
            self.ships.add(ship)

    def check_high_score(self):
        if self.stats.update_high_score():
            self.prep_high_score()
            self.new_record_timer = 180  # 3 saniye (60 FPS)

    def show_score(self):
        import pygame

        # Arka plan paneli
        panel = pygame.Surface((300, 70), pygame.SRCALPHA)
        panel.fill((0, 0, 20, 160))
        self.screen.blit(panel, (self.screen_rect.right - 320, 5))

        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)

        # Yeni rekor animasyonu
        if self.new_record_timer > 0:
            self.new_record_timer -= 1
            alpha = min(255, self.new_record_timer * 3)
            record_font = pygame.font.SysFont('Consolas', 22, bold=True)
            record_img = record_font.render("★ YENİ REKOR! ★", True, (255, 220, 0))
            record_img.set_alpha(alpha)
            record_rect = record_img.get_rect(centerx=self.screen_rect.centerx, top=50)
            self.screen.blit(record_img, record_rect)


import pygame
