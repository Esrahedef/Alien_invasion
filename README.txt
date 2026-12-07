=========================================
  MIS 106 - Dönem Projesi: Alien Invasion
  Asst. Prof. Ahmet BÜYÜKEKE
=========================================

KURULUM
-------
  pip install pygame

ÇALIŞTIRMA
----------
  python alien_invasion.py

KONTROLLER
----------
  ← →     : Gemi hareketi
  SPACE   : Ateş et
  P       : Oyunu başlat / yeniden başlat
  ESC / Q : Çıkış

DOSYA YAPISI
------------
  alien_invasion.py   → Ana yönetici sınıf ve oyun döngüsü
  settings.py         → Tüm hız, renk ve boyut ayarları
  game_stats.py       → İstatistik ve high score dosya I/O
  scoreboard.py       → Ekran HUD (skor, seviye, can)
  ship.py             → Oyuncu gemi sınıfı
  bullet.py           → Mermi sınıfı
  alien.py            → Uzaylı sınıfı (3 farklı tür)
  high_score.txt      → En yüksek skor (kalıcı veri)
  images/             → Görsel dosyaları (isteğe bağlı)
  README.txt          → Bu dosya

ZORUNLU GEREKSİNİMLER KARŞILAMA TABLOSU
-----------------------------------------
  ✓ Gelişmiş Skor Sistemi   → Her uzaylı türü farklı puan verir
                               (normal: 50, hızlı: 100, güçlü: 150)
                               Anlık skor HUD'da gösterilir.

  ✓ Seviye Sistemi          → Filo temizlenince seviye atlar.
                               Her seviyede gemi, mermi ve uzaylı hızı
                               settings.speedup_scale ile artar.

  ✓ Kalıcı Veri (High Score)→ high_score.txt'e yazılır/okunur.
                               GameStats._load_high_score() başlangıçta okur,
                               _save_high_score() yeni rekorla günceller.

  ✓ Hafıza Yönetimi         → _update_bullets() içinde ekrandan çıkan
                               mermiler bullets listesinden silinir.
                               Çarpışan uzaylılar groupcollide ile otomatik temizlenir.

  ✓ OOP Mimari              → Her varlık ayrı sınıf (Ship, Bullet, Alien).
                               GameStats istatistikleri, Scoreboard HUD'ı yönetir.
                               AlienInvasion ana koordinatör sınıfıdır.

  ✓ Özgünlük                → 3 farklı uzaylı türü (normal/fast/tough),
                               programatik çizilen görseller,
                               yıldız arkaplanı, seviye geçiş animasyonu,
                               yeni rekor bildirimi, renkli HUD paneli.
