import pygame
from pygame.math import Vector2
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *
from core.animation import PixelArtGenerator, Projectile


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, character_type="knight", stats=None, difficulty="normal"):
        super().__init__()
        
        self.character_type = character_type
        self.stats = stats
        
        char_data = CHARACTERS[character_type]
        
        self.base_health = char_data["base_health"]
        if stats:
            self.base_health += stats.health_bonus
        self.max_health = self.base_health
        self.health = self.max_health
        
        self.base_speed = char_data["base_speed"]
        if stats:
            self.base_speed += stats.speed_bonus
        
        self.base_jump_force = char_data["base_jump"]
        if stats:
            self.base_jump_force += stats.jump_bonus
        
        self.skill = char_data["skill"]
        self.skill_name = char_data["skill_name"]
        self.skill_cooldown = SKILL_COOLDOWNS.get(self.skill, 10000)
        self.skill_last_used = -self.skill_cooldown
        self.skill_active = False
        self.skill_duration = 0
        
        self.difficulty_settings = DIFFICULTY_SETTINGS[difficulty]
        self.speed = self.base_speed * (self.difficulty_settings["player_speed"] / 5)
        self.jump_force = self.base_jump_force * (abs(self.base_jump_force) / abs(self.difficulty_settings["jump_force"]))
        
        self.animations = PixelArtGenerator.create_character_frames(character_type)
        self.current_animation = "idle"
        self.facing_right = True
        
        self.velocity = Vector2(0, 0)
        self.on_ground = False
        
        self.width = 48
        self.height = 64
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        self.damage_taken_this_level = 0
        self.projectiles = []
        self.is_invincible = False
        self.invincible_timer = 0
        
        self.is_dashing = False
        self.dash_direction = 1
        self.dash_timer = 0
        
        self.is_speed_boosted = False
        self.speed_boost_timer = 0
        
        self.is_shield_active = False
        self.shield_timer = 0
    
    def update(self, keys, platforms, dt):
        if self.is_invincible:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.is_invincible = False
        
        if self.is_dashing:
            self.dash_timer -= dt
            if self.dash_timer <= 0:
                self.is_dashing = False
            else:
                self.rect.x += self.dash_direction * 15
                self._check_boundaries()
                self._check_platform_collision_x(platforms)
                return
        
        if self.is_speed_boosted:
            self.speed_boost_timer -= dt
            if self.speed_boost_timer <= 0:
                self.is_speed_boosted = False
        
        if self.is_shield_active:
            self.shield_timer -= dt
            if self.shield_timer <= 0:
                self.is_shield_active = False
        
        self.velocity.x = 0
        
        current_speed = self.speed * 2 if self.is_speed_boosted else self.speed
        
        if keys[pygame.K_LEFT]:
            self.velocity.x = -current_speed
            self.facing_right = False
        if keys[pygame.K_RIGHT]:
            self.velocity.x = current_speed
            self.facing_right = True
        
        if keys[pygame.K_UP] and self.on_ground:
            self.velocity.y = self.jump_force
            self.on_ground = False
            self.current_animation = "jump"
        
        self.velocity.y += GRAVITY
        if self.velocity.y > MAX_FALL_SPEED:
            self.velocity.y = MAX_FALL_SPEED
        
        self.rect.x += self.velocity.x
        self._check_boundaries()
        self._check_platform_collision_x(platforms)
        
        self.rect.y += self.velocity.y
        self._check_platform_collision_y(platforms)
        
        if self.velocity.x != 0 and self.on_ground:
            self.current_animation = "walk"
        elif self.velocity.y != 0:
            self.current_animation = "jump"
        else:
            self.current_animation = "idle"
        
        if self.current_animation in self.animations:
            self.image = self.animations[self.current_animation].update(dt)
            if not self.facing_right:
                self.image = pygame.transform.flip(self.image, True, False)
        
        self._update_projectiles(platforms)
    
    def use_skill(self, current_time):
        if current_time - self.skill_last_used < self.skill_cooldown:
            return False
        
        self.skill_last_used = current_time
        
        if self.skill == "shield":
            self.is_shield_active = True
            self.shield_timer = 5000
            self.skill_active = True
            self.skill_duration = 5000
        
        elif self.skill == "speed":
            self.is_speed_boosted = True
            self.speed_boost_timer = 3000
            self.skill_active = True
            self.skill_duration = 3000
        
        elif self.skill == "attack":
            direction = 1 if self.facing_right else -1
            projectile_type = "arrow" if self.character_type == "archer" else "magic"
            projectile = Projectile(
                self.rect.centerx,
                self.rect.centery,
                direction,
                projectile_type
            )
            self.projectiles.append(projectile)
        
        elif self.skill == "dash":
            self.is_dashing = True
            self.dash_direction = 1 if self.facing_right else -1
            self.dash_timer = 200
            self.is_invincible = True
            self.invincible_timer = 300
        
        return True
    
    def take_damage(self, amount):
        if self.is_invincible or self.is_shield_active:
            return 0
        
        self.health -= amount
        self.damage_taken_this_level += amount
        self.is_invincible = True
        self.invincible_timer = 1500
        
        self.current_animation = "hurt"
        if "hurt" in self.animations:
            self.animations["hurt"].reset()
        
        return amount
    
    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
    
    def _update_projectiles(self, platforms):
        for projectile in self.projectiles[:]:
            projectile.update()
            
            if not projectile.active:
                self.projectiles.remove(projectile)
                continue
            
            for platform in platforms:
                if projectile.get_rect().colliderect(platform.rect):
                    projectile.active = False
                    if projectile in self.projectiles:
                        self.projectiles.remove(projectile)
                    break
    
    def _check_boundaries(self):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        if self.rect.top < 0:
            self.rect.top = 0
            self.velocity.y = 0
    
    def _check_platform_collision_x(self, platforms):
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.velocity.x > 0:
                self.rect.right = platform.rect.left
            elif self.velocity.x < 0:
                self.rect.left = platform.rect.right
    
    def _check_platform_collision_y(self, platforms):
        self.on_ground = False
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.velocity.y > 0:
                self.rect.bottom = platform.rect.top
                self.velocity.y = 0
                self.on_ground = True
            elif self.velocity.y < 0:
                self.rect.top = platform.rect.bottom
                self.velocity.y = 0
    
    def get_skill_cooldown_percent(self, current_time):
        time_since_use = current_time - self.skill_last_used
        if time_since_use >= self.skill_cooldown:
            return 1.0
        return time_since_use / self.skill_cooldown
    
    def render(self, screen):
        if self.is_invincible and (pygame.time.get_ticks() // 100) % 2 == 0:
            temp_surface = self.image.copy()
            temp_surface.fill((255, 255, 255, 128), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(temp_surface, self.rect.topleft)
        else:
            screen.blit(self.image, self.rect.topleft)
        
        if self.is_shield_active:
            shield_surface = pygame.Surface((self.width + 20, self.height + 20), pygame.SRCALPHA)
            pygame.draw.circle(shield_surface, (*CYAN, 100), 
                             (self.width // 2 + 10, self.height // 2 + 10), 
                             max(self.width, self.height) // 2 + 5)
            pygame.draw.circle(shield_surface, (*CYAN, 200), 
                             (self.width // 2 + 10, self.height // 2 + 10), 
                             max(self.width, self.height) // 2 + 5, 3)
            screen.blit(shield_surface, (self.rect.x - 10, self.rect.y - 10))
        
        if self.is_speed_boosted:
            for i in range(3):
                trail_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
                trail_surface.fill((*WHITE, 30 - i * 10))
                offset = -self.dash_direction * (i + 1) * 10 if self.is_dashing else -self.velocity.x * (i + 1) * 2
                screen.blit(trail_surface, (self.rect.x + offset, self.rect.y))
        
        for projectile in self.projectiles:
            projectile.render(screen)
