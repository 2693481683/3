import pygame
import sys
import time
import json
import os
from settings import *
from player import Player
from level import Level
from enemy import Enemy
from item import Item


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("像素冒险闯关")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.level_complete = False
        self.current_level = 1
        self.max_level = 3
        self.score = 0
        self.start_time = 0
        self.font = pygame.font.Font(None, 36)
        
        self.load_save()
        self.setup_level()
    
    def load_save(self):
        save_path = "save.json"
        if os.path.exists(save_path):
            try:
                with open(save_path, "r") as f:
                    data = json.load(f)
                    self.current_level = data.get("level", 1)
                    if self.current_level > self.max_level:
                        self.current_level = 1
            except:
                self.current_level = 1
    
    def save_progress(self):
        save_path = "save.json"
        with open(save_path, "w") as f:
            json.dump({"level": self.current_level}, f)
    
    def setup_level(self):
        self.player = Player(100, SCREEN_HEIGHT - 150)
        self.level = Level(self.current_level)
        self.enemies = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        
        for enemy_data in self.level.enemies:
            enemy = Enemy(enemy_data["x"], enemy_data["y"], 
                         enemy_data.get("width", 50), enemy_data.get("height", 50),
                         enemy_data.get("type", "basic"))
            self.enemies.add(enemy)
        
        for item_data in self.level.items:
            item = Item(item_data["x"], item_data["y"], item_data.get("type", "health"))
            self.items.add(item)
        
        self.start_time = time.time()
        self.game_over = False
        self.level_complete = False
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and self.game_over:
                    self.setup_level()
                elif event.key == pygame.K_n and self.level_complete:
                    if self.current_level < self.max_level:
                        self.current_level += 1
                        self.save_progress()
                        self.setup_level()
                    else:
                        self.running = False
    
    def update(self):
        if not self.game_over and not self.level_complete:
            keys = pygame.key.get_pressed()
            self.player.update(keys, self.level.platforms)
            
            self.enemies.update()
            for enemy in self.enemies:
                self.check_enemy_platform_collision(enemy)
            
            self.check_collisions()
            self.check_level_complete()
            
            if self.player.health <= 0:
                self.game_over = True
                self.current_level = 1
                self.save_progress()
    
    def check_enemy_platform_collision(self, enemy):
        enemy.rect.x += enemy.velocity.x
        platform_hits = pygame.sprite.spritecollide(enemy, self.level.platforms, False)
        for platform in platform_hits:
            if enemy.velocity.x > 0:
                enemy.rect.right = platform.rect.left
                enemy.direction = -1
            elif enemy.velocity.x < 0:
                enemy.rect.left = platform.rect.right
                enemy.direction = 1
        
        enemy.velocity.y += GRAVITY
        enemy.rect.y += enemy.velocity.y
        platform_hits = pygame.sprite.spritecollide(enemy, self.level.platforms, False)
        for platform in platform_hits:
            if enemy.velocity.y > 0:
                enemy.rect.bottom = platform.rect.top
                enemy.velocity.y = 0
            elif enemy.velocity.y < 0:
                enemy.rect.top = platform.rect.bottom
                enemy.velocity.y = 0
    
    def check_collisions(self):
        for enemy in self.enemies:
            if pygame.sprite.collide_rect(self.player, enemy):
                if self.player.velocity.y > 0 and self.player.rect.bottom < enemy.rect.centery:
                    enemy.kill()
                    self.score += 100
                else:
                    self.player.health -= 20
                    if self.player.rect.x < enemy.rect.x:
                        self.player.rect.x -= 30
                    else:
                        self.player.rect.x += 30
        
        for item in self.items:
            if pygame.sprite.collide_rect(self.player, item):
                if item.type == "health":
                    self.player.health = min(100, self.player.health + 30)
                item.kill()
    
    def check_level_complete(self):
        goal = self.level.goal
        if self.player.rect.colliderect(goal):
            self.level_complete = True
            elapsed_time = int(time.time() - self.start_time)
            time_bonus = max(0, 1000 - elapsed_time * 10)
            self.score += time_bonus
            self.save_progress()
    
    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)
        
        self.level.draw(self.screen)
        self.items.draw(self.screen)
        self.enemies.draw(self.screen)
        self.player.draw(self.screen)
        
        self.draw_ui()
        
        if self.game_over:
            self.draw_game_over()
        elif self.level_complete:
            self.draw_level_complete()
        
        pygame.display.flip()
    
    def draw_ui(self):
        health_text = self.font.render(f"生命: {self.player.health}", True, WHITE)
        self.screen.blit(health_text, (10, 10))
        
        pygame.draw.rect(self.screen, RED, (10, 50, 100, 20))
        pygame.draw.rect(self.screen, GREEN, (10, 50, self.player.health, 20))
        pygame.draw.rect(self.screen, WHITE, (10, 50, 100, 20), 2)
        
        score_text = self.font.render(f"积分: {self.score}", True, WHITE)
        self.screen.blit(score_text, (SCREEN_WIDTH - 150, 10))
        
        level_text = self.font.render(f"关卡: {self.current_level}/{self.max_level}", True, WHITE)
        self.screen.blit(level_text, (SCREEN_WIDTH // 2 - 60, 10))
        
        if not self.game_over and not self.level_complete:
            elapsed_time = int(time.time() - self.start_time)
            time_text = self.font.render(f"时间: {elapsed_time}秒", True, WHITE)
            self.screen.blit(time_text, (10, 80))
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render("游戏结束！", True, RED)
        restart_text = self.font.render("按 R 键重新开始", True, WHITE)
        
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(game_over_text, text_rect)
        
        text_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(restart_text, text_rect)
    
    def draw_level_complete(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        if self.current_level < self.max_level:
            level_complete_text = self.font.render(f"关卡 {self.current_level} 完成！", True, GREEN)
            next_text = self.font.render("按 N 键进入下一关", True, WHITE)
        else:
            level_complete_text = self.font.render("恭喜通关！", True, GREEN)
            next_text = self.font.render("按 N 键退出游戏", True, WHITE)
        
        text_rect = level_complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(level_complete_text, text_rect)
        
        text_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(next_text, text_rect)
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
