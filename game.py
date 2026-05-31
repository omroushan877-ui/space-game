import os
# Force compatibility flags to fix silent exits in Python 3.13
os.environ["ARCADE_DISABLE_AUDIO"] = "1"
os.environ["PYGLET_DEBUG_GL"] = "0"
os.environ["PYGLET_SHADOW_WINDOW"] = "0"

import arcade
import math
import random

# --- Game Constants ---
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Space Shooter - Production Build"

PLAYER_SPEED = 5
PLAYER_BULLET_SPEED = 12
ENEMY_SPEED = 2
ENEMY_BULLET_SPEED = 6
BOSS_SPEED = 1.5

FIRING_COOLDOWN = 0.2
RAPID_FIRE_COOLDOWN = 0.08

class PlayerBullet(arcade.SpriteSolidColor):
    def __init__(self, x, y, angle):
        super().__init__(width=4, height=12, color=arcade.color.YELLOW)
        self.center_x = x
        self.center_y = y
        self.angle = angle
        self.change_x = math.cos(math.radians(angle)) * PLAYER_BULLET_SPEED
        self.change_y = math.sin(math.radians(angle)) * PLAYER_BULLET_SPEED

    def update(self):
        self.center_x += self.change_x
        self.center_y += self.change_y
        if (self.center_x < 0 or self.center_x > SCREEN_WIDTH or 
            self.center_y < 0 or self.center_y > SCREEN_HEIGHT):
            self.remove_from_sprite_lists()

class EnemyBullet(arcade.SpriteSolidColor):
    def __init__(self, x, y, angle):
        super().__init__(width=6, height=6, color=arcade.color.RED)
        self.center_x = x
        self.center_y = y
        self.angle = angle
        self.change_x = math.cos(math.radians(angle)) * ENEMY_BULLET_SPEED
        self.change_y = math.sin(math.radians(angle)) * ENEMY_BULLET_SPEED

    def update(self):
        self.center_x += self.change_x
        self.center_y += self.change_y
        if (self.center_x < 0 or self.center_x > SCREEN_WIDTH or 
            self.center_y < 0 or self.center_y > SCREEN_HEIGHT):
            self.remove_from_sprite_lists()

class Particle(arcade.SpriteSolidColor):
    def __init__(self, x, y, color):
        size = random.randint(2, 5)
        super().__init__(width=size, height=size, color=color)
        self.center_x = x
        self.center_y = y
        angle = random.uniform(0, 360)
        speed = random.uniform(1, 4)
        self.change_x = math.cos(math.radians(angle)) * speed
        self.change_y = math.sin(math.radians(angle)) * speed
        self.alpha = 255

    def update(self):
        self.center_x += self.change_x
        self.center_y += self.change_y
        self.alpha -= 5
        if self.alpha <= 0:
            self.remove_from_sprite_lists()

class PowerUp(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        self.type = random.choice(["RAPID_FIRE", "SHIELD", "HEALTH"])
        color = arcade.color.GREEN if self.type == "HEALTH" else (
            arcade.color.CYAN if self.type == "SHIELD" else arcade.color.GOLD
        )
        super().__init__(width=16, height=16, color=color)
        self.center_x = x
        self.center_y = y

class ChasingEnemy(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        super().__init__(width=24, height=24, color=arcade.color.BLUE)
        self.center_x = x
        self.center_y = y
        self.health = 50
        self.max_health = 50

    def update_tracking(self, player_x, player_y):
        dx = player_x - self.center_x
        dy = player_y - self.center_y
        angle = math.atan2(dy, dx)
        self.angle = math.degrees(angle)
        self.change_x = math.cos(angle) * ENEMY_SPEED
        self.change_y = math.sin(angle) * ENEMY_SPEED
        self.center_x += self.change_x
        self.center_y += self.change_y

class ShootingEnemy(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        super().__init__(width=26, height=26, color=arcade.color.RED)
        self.center_x = x
        self.center_y = y
        self.health = 40
        self.max_health = 40
        self.shoot_cooldown = random.uniform(1.0, 2.5)

    def update_behavior(self, player_x, player_y, delta_time, bullet_list):
        dx = player_x - self.center_x
        dy = player_y - self.center_y
        angle = math.atan2(dy, dx)
        self.angle = math.degrees(angle)
        
        distance = math.sqrt(dx**2 + dy**2)
        if distance > 250:
            self.center_x += math.cos(angle) * ENEMY_SPEED
            self.center_y += math.sin(angle) * ENEMY_SPEED
            
        self.shoot_cooldown -= delta_time
        if self.shoot_cooldown <= 0:
            bullet = EnemyBullet(self.center_x, self.center_y, self.angle)
            bullet_list.append(bullet)
            self.shoot_cooldown = 2.0

class BossEnemy(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        super().__init__(width=80, height=60, color=arcade.color.MAGENTA)
        self.center_x = x
        self.center_y = y
        self.health = 1000
        self.max_health = 1000
        self.attack_cooldown = 1.5
        self.attack_mode = 0

    def update_boss(self, player_x, player_y, delta_time, bullet_list):
        dx = player_x - self.center_x
        dy = player_y - self.center_y
        angle = math.atan2(dy, dx)
        self.angle = math.degrees(angle)
        
        self.center_x += math.cos(angle) * BOSS_SPEED
        self.center_y += math.sin(angle) * BOSS_SPEED
        
        self.attack_cooldown -= delta_time
        if self.attack_cooldown <= 0:
            self.attack_mode = random.choice([0, 1]) # Added explicit options array to clear structural crashes
            if self.attack_mode == 0:
                for a in range(0, 360, 45):
                    bullet = EnemyBullet(self.center_x, self.center_y, a)
                    bullet_list.append(bullet)
                self.attack_cooldown = 2.0
            else:
                for offset in [-15, 0, 15]:
                    bullet = EnemyBullet(self.center_x, self.center_y, self.angle + offset)
                    bullet_list.append(bullet)
                self.attack_cooldown = 1.2

class SpaceShooterGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)
        
        self.player_bullets = arcade.SpriteList()
        self.enemy_bullets = arcade.SpriteList()
        self.chasers = arcade.SpriteList()
        self.shooters = arcade.SpriteList()
        self.boss_list = arcade.SpriteList()
        self.particles = arcade.SpriteList()
        self.powerups = arcade.SpriteList()
        
        self.player_x = SCREEN_WIDTH // 2
        self.player_y = SCREEN_HEIGHT // 2
        self.player_angle = 0
        self.player_radius = 20
        self.player_health = 100
        self.player_max_health = 100
        self.score = 0
        
        self.keys_pressed = set()
        self.shoot_timer = 0.0
        self.enemy_spawn_timer = 2.0
        
        self.rapid_fire_time = 0.0
        self.shield_time = 0.0

    def spawn_particles(self, x, y, color, count=15):
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def on_draw(self):
        self.clear()
        
        self.powerups.draw()
        self.player_bullets.draw()
        self.enemy_bullets.draw()
        self.chasers.draw()
        self.shooters.draw()
        self.boss_list.draw()
        self.particles.draw()
        
        if self.player_health > 0:
            if self.shield_time > 0:
                arcade.draw_circle_outline(self.player_x, self.player_y, self.player_radius + 10, arcade.color.CYAN, 2)
            
            tip_x = self.player_x + self.player_radius * math.cos(math.radians(self.player_angle))
            tip_y = self.player_y + self.player_radius * math.sin(math.radians(self.player_angle))
            left_x = self.player_x + (self.player_radius * 0.7) * math.cos(math.radians(self.player_angle + 135))
            left_y = self.player_y + (self.player_radius * 0.7) * math.sin(math.radians(self.player_angle + 135))
            right_x = self.player_x + (self.player_radius * 0.7) * math.cos(math.radians(self.player_angle - 135))
            right_y = self.player_y + (self.player_radius * 0.7) * math.sin(math.radians(self.player_angle - 135))
            
            arcade.draw_triangle_filled(tip_x, tip_y, left_x, left_y, right_x, right_y, arcade.color.WHITE)
            
        for enemy in self.chasers:
            self.draw_health_bar(enemy.center_x, enemy.top + 8, enemy.health, enemy.max_health)
        for enemy in self.shooters:
            self.draw_health_bar(enemy.center_x, enemy.top + 8, enemy.health, enemy.max_health)
        for boss in self.boss_list:
            self.draw_health_bar(boss.center_x, boss.top + 15, boss.health, boss.max_health, width=100)

        arcade.draw_text(f"SCORE: {self.score}", 20, SCREEN_HEIGHT - 35, arcade.color.WHITE, 16)
        self.draw_health_bar(110, SCREEN_HEIGHT - 50, self.player_health, self.player_max_health, width=150, height=15)
        arcade.draw_text("HP:", 20, SCREEN_HEIGHT - 60, arcade.color.WHITE, 12)
        
        if self.player_health <= 0:
            arcade.draw_text("GAME OVER", SCREEN_WIDTH//2, SCREEN_HEIGHT//2, arcade.color.RED, 36, anchor_x="center")

    def draw_health_bar(self, cx, cy, current, maximum, width=30, height=4):
        if current <= 0: return
        ratio = max(0.0, min(1.0, current / maximum))
        arcade.draw_rectangle_filled(cx, cy, width, height, arcade.color.DARK_RED)
        arcade.draw_rectangle_filled(cx - (width * (1 - ratio) / 2), cy, width * ratio, height, arcade.color.GREEN)

    def on_update(self, delta_time):
        if self.player_health <= 0:
            self.particles.update()
            return

        self.particles.update()
        
        if self.rapid_fire_time > 0: self.rapid_fire_time -= delta_time
        if self.shield_time > 0: self.shield_time -= delta_time

        if arcade.key.W in self.keys_pressed: self.player_y += PLAYER_SPEED
        if arcade.key.S in self.keys_pressed: self.player_y -= PLAYER_SPEED
        if arcade.key.A in self.keys_pressed: self.player_x -= PLAYER_SPEED



