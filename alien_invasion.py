import sys
import pygame
import random
from time import sleep

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion — MIS 106")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.stars = self._generate_stars(120)

        self._init_sounds()

        self.level_up_timer = 0

 

    def _generate_stars(self, count):
        return [
            (random.randint(0, self.settings.screen_width),
             random.randint(0, self.settings.screen_height),
             random.randint(1, 3))  # boyut
            for _ in range(count)
        ]

    def _init_sounds(self):
        self.shoot_sound = None
        self.explosion_sound = None
        try:
            pygame.mixer.init()
            # Ses dosyaları varsa yükle
        except Exception:
            pass  # Ses olmadan devam et

   

    def run_game(self):
        while True:
            self._check_events()

            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)  # 60 FPS sınırı



    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p:
            if not self.stats.game_active:
                self._start_game()
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_play_button(self, mouse_pos):
        button_rect = pygame.Rect(
            self.settings.screen_width // 2 - 80,
            self.settings.screen_height // 2 + 10,
            160, 50
        )
        if button_rect.collidepoint(mouse_pos) and not self.stats.game_active:
            self._start_game()

    

    def _start_game(self):
        
        self.settings.initialize_dynamic_settings()

        self.stats.reset_stats()
        self.sb.prep_score()
        self.sb.prep_level()
        self.sb.prep_ships()

        self.aliens.empty()
        self.bullets.empty()

        self._create_fleet()
        self.ship.center_ship()

        pygame.mouse.set_visible(False)

        self.stats.game_active = True

    def _game_over(self):
        self.stats.game_active = False
        self.sb.check_high_score()
        pygame.mouse.set_visible(True)

    

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if collisions:
            for aliens_hit in collisions.values():
                for alien in aliens_hit:
                    self.stats.score += alien.get_points()
            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            self._start_new_level()



    def _start_new_level(self):
        self.bullets.empty()
        self.settings.increase_speed()
        self.stats.level += 1
        self.sb.prep_level()
        self._create_fleet()
        self.level_up_timer = 120  


    def _create_fleet(self):
        
        level = self.stats.level

        alien = Alien(self, 'normal')
        alien_width, alien_height = alien.rect.size

        current_x = alien_width
        current_y = alien_height + 20

        row = 0
        while current_y < (self.settings.screen_height - 4 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                if level >= 3 and random.random() < 0.15:
                    atype = 'tough'
                elif level >= 2 and random.random() < 0.20:
                    atype = 'fast'
                else:
                    atype = 'normal'

                self._create_alien(current_x, current_y, atype)
                current_x += 2 * alien_width

            current_x = alien_width
            current_y += int(1.6 * alien_height)
            row += 1

            if row >= 4: 
                break

    def _create_alien(self, x_position, y_position, alien_type='normal'):
        new_alien = Alien(self, alien_type)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            self.aliens.empty()
            self.bullets.empty()

            self._create_fleet()
            self.ship.center_ship()

            sleep(0.5)  
        else:
            self._game_over()

   

    def _update_screen(self):
      
        self.screen.fill(self.settings.bg_color)

        self._draw_stars()

        if self.stats.game_active:
            self.ship.draw_ship()
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
            self.aliens.draw(self.screen)

            self.sb.show_score()

            if self.level_up_timer > 0:
                self._draw_level_up_effect()
                self.level_up_timer -= 1
        else:
            self._draw_menu()

        pygame.display.flip()

    def _draw_stars(self):
        for x, y, size in self.stars:
            brightness = random.randint(150, 255)
            pygame.draw.circle(self.screen, (brightness, brightness, brightness), (x, y), size)

    def _draw_level_up_effect(self):
        alpha = min(255, self.level_up_timer * 4)
        font = pygame.font.SysFont('Consolas', 52, bold=True)
        text = font.render(f"SEVİYE {self.stats.level}!", True, (255, 220, 50))
        text.set_alpha(alpha)
        rect = text.get_rect(center=(self.settings.screen_width // 2,
                                     self.settings.screen_height // 2))
        self.screen.blit(text, rect)

    def _draw_menu(self):
        sw, sh = self.settings.screen_width, self.settings.screen_height
        font_title = pygame.font.SysFont('Consolas', 64, bold=True)
        font_sub = pygame.font.SysFont('Consolas', 30)
        font_info = pygame.font.SysFont('Consolas', 22)

        title = font_title.render("ALIEN INVASION", True, (0, 220, 255))
        title_rect = title.get_rect(centerx=sw // 2, y=sh // 5)
        self.screen.blit(title, title_rect)

        high_score_str = f"EN YÜKSEK SKOR: {self.stats.high_score:,}"
        hs_img = font_sub.render(high_score_str, True, (255, 200, 50))
        hs_rect = hs_img.get_rect(centerx=sw // 2, y=sh // 5 + 90)
        self.screen.blit(hs_img, hs_rect)

        button_rect = pygame.Rect(sw // 2 - 80, sh // 2 + 10, 160, 50)
        pygame.draw.rect(self.screen, (0, 160, 100), button_rect, border_radius=10)
        pygame.draw.rect(self.screen, (0, 255, 180), button_rect, 2, border_radius=10)
        play_text = font_sub.render("OYNA [P]", True, (255, 255, 255))
        play_rect = play_text.get_rect(center=button_rect.center)
        self.screen.blit(play_text, play_rect)

        controls = [
            "← → : Hareket",
            "SPACE : Ateş Et",
            "ESC / Q : Çıkış",
        ]
        for i, ctrl in enumerate(controls):
            img = font_info.render(ctrl, True, (160, 160, 200))
            rect = img.get_rect(centerx=sw // 2, y=sh // 2 + 80 + i * 28)
            self.screen.blit(img, rect)

        self._draw_alien_legend()

    def _draw_alien_legend(self):
        font = pygame.font.SysFont('Consolas', 18)
        sw, sh = self.settings.screen_width, self.settings.screen_height

        legend_items = [
            ("Normal Uzaylı",  "50 puan",   (0, 220, 100)),
            ("Hızlı Uzaylı",   "100 puan",  (255, 180, 0)),
            ("Güçlü Uzaylı",   "150 puan",  (200, 50, 255)),
        ]

        start_y = sh - 110
        for i, (name, pts, color) in enumerate(legend_items):
            pygame.draw.circle(self.screen, color,
                               (sw // 2 - 120, start_y + i * 28), 7)
            txt = font.render(f"{name}  —  {pts}", True, (200, 200, 220))
            self.screen.blit(txt, (sw // 2 - 108, start_y + i * 28 - 9))



if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
