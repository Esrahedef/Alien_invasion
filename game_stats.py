class GameStats:

    HIGH_SCORE_FILE = 'high_score.txt'

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()

        # Oyun başlangıçta aktif değil (menü ekranında)
        self.game_active = False

        # En yüksek skoru dosyadan yükle (kalıcı veri)
        self.high_score = self._load_high_score()

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def _load_high_score(self):
        try:
            with open(self.HIGH_SCORE_FILE, 'r') as f:
                content = f.read().strip()
                return int(content) if content.isdigit() else 0
        except FileNotFoundError:
            # Dosya yoksa sıfırdan başla ve dosyayı oluştur
            self._save_high_score(0)
            return 0
        except (ValueError, IOError):
            return 0

    def _save_high_score(self, score):
        try:
            with open(self.HIGH_SCORE_FILE, 'w') as f:
                f.write(str(score))
        except IOError as e:
            print(f"Hata: En yüksek skor kaydedilemedi. {e}")

    def update_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score(self.high_score)
            return True  # Yeni rekor kırıldı
        return False
