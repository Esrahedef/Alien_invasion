# Alien Invasion

A 2D arcade space shooter built with Python and Pygame. The game features multiple alien types with distinct point values, progressive difficulty scaling, persistent high-score tracking, and programmatic graphics.

**Author:** Esra Hedef

## Installation

```bash
-----------
pip install pygame


How to Run
----------
  python alien_invasion.py

Controls
----------
  ← →     : Move ship left / right
  SPACE   : Fire bullet
  P       : Start / Restart game
  ESC / Q : Quit game

Project Structure
------------------
Plaintext

alien_invasion/
├── alien_invasion.py   # Main game controller and event loop
├── settings.py         # Speed, color, and screen dimension configurations
├── game_stats.py       # Game statistics and persistent high-score file I/O
├── scoreboard.py       # On-screen HUD (score, high score, level, remaining ships)
├── ship.py             # Player spaceship class
├── bullet.py           # Projectile mechanics
├── alien.py            # Alien entity class (3 distinct enemy types)
├── high_score.txt      # Persistent high-score storage
├── images/             # Optional sprite assets
└── README.md           # Project documentation

Key Features & Technical Architecture
-----------------------------------------
Tiered Scoring System: Different alien types award distinct points (Normal: 50, Fast: 100, Tough: 150), with real-time updates displayed on the HUD.

Dynamic Level Progression: Clearing an entire alien fleet advances the player to the next level, scaling ship, bullet, and alien speeds via settings.speedup_scale.

Persistent High Score (high_score.txt): GameStats._load_high_score() reads the saved record on startup, and _save_high_score() automatically updates the file when a new high score is achieved.

Memory Management: Off-screen projectiles are removed from the active bullets list inside _update_bullets(), while collided entities are automatically cleaned up using pygame.sprite.groupcollide.

Object-Oriented Design: Modular separation of concerns across Ship, Bullet, Alien, GameStats, and Scoreboard, orchestrated by the main AlienInvasion class.

Custom Visuals & UX: Features three distinct enemy types (normal, fast, tough), programmatically rendered graphics, a starfield background, level transition animations, new high-score notifications, and a color-coded HUD panel.