# Space Shooter

A classic arcade-style space shooter game built with Python and the Arcade library. Battle waves of enemies, dodge incoming fire, collect power-ups, and defeat the boss to survive!

## Features

- **Multiple Enemy Types**: Encounter three distinct enemy classes with unique behaviors
  - **Chasers** (Blue): Relentlessly pursue the player
  - **Shooters** (Red): Maintain distance and fire projectiles at the player
  - **Boss** (Magenta): Epic final battle with two distinct attack patterns
- **Dynamic Power-Ups**: Collect randomly spawned power-ups for temporary advantages
  - **Rapid Fire**: Drastically increased firing rate
  - **Shield**: Temporary protection from enemy fire
  - **Health**: Restore lost health
- **Particle Effects**: Explosive visual feedback on enemy defeats
- **Health System**: Track player and enemy health with visual bars
- **Score System**: Accumulate points by defeating enemies
- **Smooth Controls**: Responsive keyboard-based movement and rotation

## Requirements

- Python 3.7 or higher
- Arcade library (`arcade`)

## Installation

1. Install Python if you haven't already
2. Install the Arcade library:
   ```bash
   pip install arcade
   ```

## How to Run

Navigate to the game directory and run:

```bash
python game.py
```

The game window will open at 900x600 resolution.

## Controls

| Key | Action |
|-----|--------|
| **W** | Move Up |
| **S** | Move Down |
| **A** | Move Left |
| **D** | Move Right |
| **Arrow Keys** or **Mouse** | Rotate Ship (or move mouse) |
| **Space** | Fire |

## Gameplay

### Objective
Survive as long as possible by defeating enemies and collecting power-ups. Defeat the boss to progress to higher difficulties!

### Mechanics
- **Player Health**: Start with 100 HP. Lose health when hit by enemy fire
- **Enemy Spawning**: Enemies spawn periodically and become more frequent as you survive
- **Scoring**: Earn points for each enemy defeated
- **Power-Ups**: Appear randomly after enemy defeats
- **Boss Battle**: A challenging final enemy appears with complex attack patterns

### Enemy Attacks
- **Spray Attack**: Boss fires projectiles in all directions (8 bullets)
- **Targeted Attack**: Boss fires bursts directly at the player

### Tips for Success
- Keep moving to avoid enemy fire
- Use your speed to get behind enemies when possible
- Collect power-ups immediately for temporary advantages
- Watch for boss attack patterns and dodge accordingly
- Build up your score by surviving longer and defeating more enemies

## Game Constants

The game's difficulty and balance can be adjusted by modifying constants in `game.py`:

```python
PLAYER_SPEED = 5                  # Player movement speed
PLAYER_BULLET_SPEED = 12          # Projectile speed
ENEMY_SPEED = 2                   # Enemy movement speed
ENEMY_BULLET_SPEED = 6            # Enemy projectile speed
FIRING_COOLDOWN = 0.2             # Seconds between shots (normal)
RAPID_FIRE_COOLDOWN = 0.08        # Seconds between shots (rapid fire)
```

## Architecture

### Main Classes
- **PlayerBullet**: Yellow projectiles fired by the player
- **EnemyBullet**: Red projectiles fired by enemies
- **Particle**: Temporary visual effects from explosions
- **PowerUp**: Collectible items that grant temporary buffs
- **ChasingEnemy**: Enemy that tracks and chases the player
- **ShootingEnemy**: Enemy that maintains distance and fires
- **BossEnemy**: Powerful final boss with advanced AI
- **SpaceShooterGame**: Main game window and logic handler

## Performance Notes

- The game disables audio and GUI shadows for compatibility with Python 3.13+
- Optimized sprite rendering using Arcade's SpriteList system
- Particle effects are automatically cleaned up when their alpha reaches 0

## License

Free to use and modify for educational and personal purposes.

## Future Enhancements

Potential additions for future versions:
- Sound effects and background music
- Multiple difficulty levels
- Weapon variety and upgrades
- Enemy formations and patterns
- Leaderboard system
- Pause functionality
- Additional enemy types

---

**Enjoy the game and good luck surviving the space invasion!**
