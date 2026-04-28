import pygame
import sys
import os
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Label, ProgressBar
from game_objects.player import Player
from game_objects.level import Level
from game_objects.enemy import Enemy
from game_objects.item import Item
from core.particles import ParticleSystem
from config.settings import *


class GamePlayState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.level_num = game.current_level
        self.difficulty = game.difficulty
        self.character_type = getattr(game, 'selected_character', 'knight')
        
        theme_key = LEVEL_THEMES.get(self.level_num, "forest")
        self.theme = theme_key
        
        self.player_stats = getattr(game, 'player_stats', None)
        if not self.player_stats:
            from core.player_stats import PlayerStats
            self.player_stats = PlayerStats()
        
        self.level = Level(self.level_num, self.theme, self.difficulty)
        self.player = Player(100, SCREEN_HEIGHT - 150, self.character_type, 
                             self.player_stats, self.difficulty)
        
        self.enemies = pygame.sprite.Group()
        for enemy_data in self.level.enemies:
            enemy = Enemy(
                enemy_data["x"],
                enemy_data["y"],
                enemy_data.get("type", "basic"),
                self.difficulty
            )
            if "speed" in enemy_data:
                enemy.speed = enemy_data["speed"]
            self.enemies.add(enemy)
        
        self.items = pygame.sprite.Group()
        for item_data in self.level.items:
            item = Item(
                item_data["x"],
                item_data["y"],
                item_data.get("type", "health")
            )
            self.items.add(item)
        
        for item_data in self.level.hidden_items:
            item = Item(
                item_data["x"],
                item_data["y"],
                item_data.get("type", "health"),
                hidden=True
            )
            self.items.add(item)
        
        self.particle_system = ParticleSystem()
        
        self.start_time = time.time()
        self.elapsed_time = 0
        self.score = getattr(game, 'total_score', 0)
        self.level_score = 0
        
        self.double_score_active = False
        self.double_score_timer = 0
        self.invincible_active = False
        self.invincible_timer = 0
        self.projectile_count = 0
        
        self.game_over = False
        self.level_complete = False
        self.paused = False
        
        self.damage_taken_this_level = 0
        self.enemies_defeated_this_level = 0
        self.items_collected_this_level = 0
        self.skills_used_this_level = 0
        
        self._setup_ui()
        
        if hasattr(game, 'audio_manager'):
            game.audio_manager.play_background_music(self.theme)
    
    def _setup_ui(self):
        center_x = SCREEN_WIDTH // 2
        
        self.health_bar = ProgressBar(20, 20, 200, 25, max_value=self.player.max_health,
                                        current_value=self.player.health, color=GREEN, background_color=RED)
        
        self.score_label = Label(SCREEN_WIDTH - 20, 20, f"积分: {self.score}", 
                                   color=YELLOW, font_size=32)
        
        self.level_label = Label(center_x, 20, f"关卡 {self.level_num}", 
                                   color=WHITE, font_size=32, centered=True)
        
        self.time_label = Label(20, 55, "时间: 0秒", color=WHITE, font_size=28)
        
        self.skill_label = Label(20, 85, f"技能: {self.player.skill_name}", 
                                   color=CYAN, font_size=24)
        
        self.skill_cooldown_bar = ProgressBar(20, 110, 150, 15, max_value=100, 
                                                current_value=100, color=CYAN, background_color=GRAY)
        
        self.buff_labels = []
    
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.paused = not self.paused
                    if hasattr(self.game, 'audio_manager'):
                        self.game.audio_manager.play_sound("menu_select")
                
                if event.key == pygame.K_SPACE and not self.paused:
                    current_time = pygame.time.get_ticks()
                    if self.player.use_skill(current_time):
                        self.skills_used_this_level += 1
                        self.particle_system.create_skill_particles(
                            self.player.rect.centerx,
                            self.player.rect.centery,
                            self.player.character_type == "knight" and CYAN or
                            self.player.character_type == "archer" and GREEN or
                            self.player.character_type == "mage" and PURPLE or GRAY
                        )
                        if hasattr(self.game, 'audio_manager'):
                            self.game.audio_manager.play_sound("skill_activate")
    
    def update(self, dt):
        if self.paused:
            return
        
        if self.game_over or self.level_complete:
            return
        
        current_time = pygame.time.get_ticks()
        self.elapsed_time = int(time.time() - self.start_time)
        
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.level.platforms, dt)
        
        if self.player.rect.y > SCREEN_HEIGHT:
            self.player.health = 0
            self._trigger_game_over()
        
        self.level.update()
        self.enemies.update()
        
        for enemy in self.enemies:
            self._check_enemy_platform_collision(enemy)
        
        self.particle_system.update()
        
        for item in self.items:
            item.update(dt)
        
        self._update_buffs(dt)
        self._check_collisions()
        self._check_level_complete()
        
        self._update_ui()
        
        if self.player.health <= 0:
            self._trigger_game_over()
    
    def _update_buffs(self, dt):
        if self.double_score_active:
            self.double_score_timer -= dt
            if self.double_score_timer <= 0:
                self.double_score_active = False
        
        if self.invincible_active:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.invincible_active = False
        
        if self.invincible_active:
            self.player.is_invincible = True
    
    def _check_enemy_platform_collision(self, enemy):
        for platform in self.level.platforms:
            if enemy.rect.colliderect(platform.rect):
                if enemy.velocity.x > 0 and enemy.rect.right > platform.rect.left:
                    enemy.rect.right = platform.rect.left
                    enemy.direction = -1
                    enemy.velocity.x = -enemy.speed
                elif enemy.velocity.x < 0 and enemy.rect.left < platform.rect.right:
                    enemy.rect.left = platform.rect.right
                    enemy.direction = 1
                    enemy.velocity.x = enemy.speed
    
    def _check_collisions(self):
        for enemy in self.enemies:
            if pygame.sprite.collide_rect(self.player, enemy):
                if self.player.velocity.y > 0 and self.player.rect.bottom < enemy.rect.centery:
                    if enemy.take_damage(self.player_stats.get_total_damage() if self.player_stats else 10):
                        self.enemies_defeated_this_level += 1
                        points = 100 * (2 if self.double_score_active else 1)
                        self.score += points
                        self.level_score += points
                        self.particle_system.create_death_particles(
                            enemy.rect.centerx, enemy.rect.centery, enemy.color
                        )
                        if hasattr(self.game, 'audio_manager'):
                            self.game.audio_manager.play_sound("enemy_death")
                else:
                    if not self.invincible_active and not self.player.is_shield_active:
                        damage = self.player.take_damage(enemy.damage)
                        if damage > 0:
                            self.damage_taken_this_level += damage
                            self.particle_system.create_impact_particles(
                                self.player.rect.centerx, self.player.rect.centery, RED
                            )
                            if hasattr(self.game, 'audio_manager'):
                                self.game.audio_manager.play_sound("hurt")
        
        for item in self.items:
            if pygame.sprite.collide_rect(self.player, item):
                if item.hidden and not item.discovered:
                    item.discovered = True
                    continue
                
                effect = item.get_effect()
                self._apply_item_effect(effect)
                self.items_collected_this_level += 1
                
                item_color = (
                    RED if item.type == "health" else
                    GOLD if item.type == "coin" else
                    PURPLE if item.type == "double_score" else
                    CYAN if item.type == "invincible" else
                    BROWN if item.type == "projectile" else GOLD
                )
                
                self.particle_system.create_collect_particles(
                    item.rect.centerx, item.rect.centery, item_color
                )
                
                if hasattr(self.game, 'audio_manager'):
                    self.game.audio_manager.play_sound("collect")
                
                item.kill()
        
        for projectile in self.player.projectiles[:]:
            for enemy in self.enemies:
                if projectile.get_rect().colliderect(enemy.rect):
                    if enemy.take_damage(projectile.damage):
                        self.enemies_defeated_this_level += 1
                        points = 100 * (2 if self.double_score_active else 1)
                        self.score += points
                        self.level_score += points
                        self.particle_system.create_death_particles(
                            enemy.rect.centerx, enemy.rect.centery, enemy.color
                        )
                        if hasattr(self.game, 'audio_manager'):
                            self.game.audio_manager.play_sound("enemy_death")
                    
                    projectile.active = False
                    if projectile in self.player.projectiles:
                        self.player.projectiles.remove(projectile)
                    break
        
        if self.level.hidden_easter_egg and not self.level.easter_egg_found:
            egg_rect = pygame.Rect(
                self.level.hidden_easter_egg["x"],
                self.level.hidden_easter_egg["y"],
                40, 40
            )
            if self.player.rect.colliderect(egg_rect):
                self.level.easter_egg_found = True
                self.score += 1000
                self.particle_system.create_collect_particles(
                    egg_rect.centerx, egg_rect.centery, GOLD
                )
                if hasattr(self.game, 'audio_manager'):
                    self.game.audio_manager.play_sound("collect")
    
    def _apply_item_effect(self, effect):
        if effect["type"] == "heal":
            self.player.heal(effect["value"])
        elif effect["type"] == "score":
            points = effect["value"] * (2 if self.double_score_active else 1)
            self.score += points
            self.level_score += points
        elif effect["type"] == "double_score":
            self.double_score_active = True
            self.double_score_timer = effect["duration"]
        elif effect["type"] == "invincible":
            self.invincible_active = True
            self.invincible_timer = effect["duration"]
        elif effect["type"] == "projectile":
            self.projectile_count += effect["value"]
        elif effect["type"] == "easter_egg":
            self.score += effect["value"]
    
    def _check_level_complete(self):
        if self.player.rect.colliderect(self.level.goal):
            self._trigger_level_complete()
    
    def _trigger_game_over(self):
        self.game_over = True
        self.game.total_score = self.score
        
        if hasattr(self.game, 'audio_manager'):
            self.game.audio_manager.play_sound("player_death")
    
    def _trigger_level_complete(self):
        self.level_complete = True
        
        time_bonus = max(0, 1000 - self.elapsed_time * 10) * (2 if self.double_score_active else 1)
        self.score += time_bonus
        self.level_score += time_bonus
        
        self.game.total_score = self.score
        
        if self.player_stats:
            self.player_stats.record_enemy_defeat(self.enemies_defeated_this_level)
            self.player_stats.record_item_collect(self.items_collected_this_level)
            self.player_stats.record_level_complete(self.level_num, self.elapsed_time)
            self.player_stats.record_skill_use(self.skills_used_this_level)
            
            if self.damage_taken_this_level == 0:
                self.player_stats.record_perfect_run()
            
            if hasattr(self.game, 'achievement_manager'):
                new_achievements = self.game.achievement_manager.check_achievements(
                    self.player_stats.get_stats_dict()
                )
                
                for aid in new_achievements:
                    achievement = self.game.achievement_manager.achievements[aid]
                    if "解锁" in achievement.get("reward", ""):
                        if "弓箭手" in achievement["reward"]:
                            self.player_stats.unlock_character("archer")
                        elif "法师" in achievement["reward"]:
                            self.player_stats.unlock_character("mage")
                        elif "忍者" in achievement["reward"]:
                            self.player_stats.unlock_character("ninja")
        
        if hasattr(self.game, 'audio_manager'):
            self.game.audio_manager.play_sound("level_complete")
        
        if hasattr(self.game, 'save_manager') and hasattr(self.game, 'current_slot'):
            game_data = {
                "current_level": min(self.level_num + 1, 12),
                "total_score": self.score,
                "character_type": self.character_type,
                "difficulty": self.difficulty
            }
            if self.player_stats:
                game_data.update({
                    "player_level": self.player_stats.level,
                    "player_experience": self.player_stats.experience,
                    "unlocked_characters": self.player_stats.unlocked_characters,
                    "unlocked_levels": self.player_stats.unlocked_levels,
                    "stats": self.player_stats.get_stats_dict()
                })
            self.game.save_manager.save_game(self.game.current_slot, game_data)
    
    def _update_ui(self):
        self.health_bar.set_value(self.player.health)
        
        current_time = pygame.time.get_ticks()
        cooldown_percent = self.player.get_skill_cooldown_percent(current_time)
        self.skill_cooldown_bar.set_value(cooldown_percent * 100)
        
        self.score_label.set_text(f"积分: {self.score}")
        self.time_label.set_text(f"时间: {self.elapsed_time}秒")
    
    def render(self, screen):
        screen.fill(self.level.theme_data["sky_color"])
        
        self._draw_background(screen)
        
        self.level.render(screen)
        self.items.draw(screen)
        self.enemies.draw(screen)
        self.player.render(screen)
        
        self.particle_system.render(screen)
        
        self._draw_ui(screen)
        
        if self.paused:
            self._draw_pause_menu(screen)
        
        if self.game_over:
            self._draw_game_over(screen)
        elif self.level_complete:
            self._draw_level_complete(screen)
    
    def _draw_background(self, screen):
        import random
        
        theme_data = self.level.theme_data
        
        if self.theme == "forest":
            for i in range(10):
                x = i * 100 + 20
                y = SCREEN_HEIGHT - 150 - random.randint(0, 50)
                
                pygame.draw.rect(screen, BROWN, (x + 15, y + 40, 20, 80))
                pygame.draw.polygon(screen, DARK_GREEN, [(x + 25, y), (x, y + 50), (x + 50, y + 50)])
                pygame.draw.polygon(screen, GREEN, [(x + 25, y + 20), (x + 5, y + 60), (x + 45, y + 60)])
        
        elif self.theme == "desert":
            for i in range(8):
                x = i * 130 + 30
                y = SCREEN_HEIGHT - 120
                
                pygame.draw.rect(screen, DARK_GREEN, (x + 10, y - 60, 20, 80))
                pygame.draw.rect(screen, DARK_GREEN, (x, y - 40, 15, 10))
                pygame.draw.rect(screen, DARK_GREEN, (x + 25, y - 30, 15, 10))
        
        elif self.theme == "castle":
            for i in range(5):
                x = i * 200 + 50
                y = SCREEN_HEIGHT - 200
                
                pygame.draw.rect(screen, GRAY, (x, y, 80, 120))
                pygame.draw.rect(screen, DARK_BLUE, (x + 30, y + 30, 20, 40))
                pygame.draw.polygon(screen, PURPLE, [(x + 40, y - 30), (x, y), (x + 80, y)])
    
    def _draw_ui(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, 140), pygame.SRCALPHA)
        overlay.fill((*BLACK, 128))
        screen.blit(overlay, (0, 0))
        
        self.health_bar.render(screen)
        self.score_label.render(screen)
        self.level_label.render(screen)
        self.time_label.render(screen)
        self.skill_label.render(screen)
        self.skill_cooldown_bar.render(screen)
        
        if self.double_score_active:
            buff_label = Label(200, 85, "双倍积分!", color=PURPLE, font_size=24)
            buff_label.render(screen)
        
        if self.invincible_active:
            buff_label = Label(320, 85, "无敌中!", color=CYAN, font_size=24)
            buff_label.render(screen)
        
        if self.projectile_count > 0:
            buff_label = Label(420, 85, f"弹药: {self.projectile_count}", color=BROWN, font_size=24)
            buff_label.render(screen)
        
        if getattr(self.game, 'show_fps', False):
            fps = int(self.game.clock.get_fps())
            fps_label = Label(SCREEN_WIDTH - 80, 55, f"FPS: {fps}", color=GREEN, font_size=24)
            fps_label.render(screen)
    
    def _draw_pause_menu(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 180))
        screen.blit(overlay, (0, 0))
        
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2
        
        title_label = Label(center_x, center_y - 100, "游戏暂停", color=YELLOW, font_size=48, centered=True)
        title_label.render(screen)
        
        resume_label = Label(center_x, center_y, "按 ESC 继续游戏", color=WHITE, font_size=32, centered=True)
        resume_label.render(screen)
        
        quit_label = Label(center_x, center_y + 50, "按 Q 返回主菜单", color=GRAY, font_size=28, centered=True)
        quit_label.render(screen)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]:
            self.exit_state()
    
    def _draw_game_over(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 200))
        screen.blit(overlay, (0, 0))
        
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2
        
        title_label = Label(center_x, center_y - 120, "游戏结束", color=RED, font_size=56, centered=True)
        title_label.render(screen)
        
        score_label = Label(center_x, center_y - 60, f"最终积分: {self.score}", color=YELLOW, font_size=36, centered=True)
        score_label.render(screen)
        
        enemies_label = Label(center_x, center_y - 20, f"击败敌人: {self.enemies_defeated_this_level}", color=WHITE, font_size=28, centered=True)
        enemies_label.render(screen)
        
        items_label = Label(center_x, center_y + 20, f"收集道具: {self.items_collected_this_level}", color=WHITE, font_size=28, centered=True)
        items_label.render(screen)
        
        time_label = Label(center_x, center_y + 60, f"生存时间: {self.elapsed_time}秒", color=WHITE, font_size=28, centered=True)
        time_label.render(screen)
        
        restart_label = Label(center_x, center_y + 120, "按 R 重新开始 | 按 Q 返回主菜单", color=GRAY, font_size=28, centered=True)
        restart_label.render(screen)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            self.__init__(self.game)
        elif keys[pygame.K_q]:
            self.exit_state()
    
    def _draw_level_complete(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 180))
        screen.blit(overlay, (0, 0))
        
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2
        
        if self.level_num <= 10:
            title_label = Label(center_x, center_y - 120, f"关卡 {self.level_num} 完成!", color=GREEN, font_size=56, centered=True)
        else:
            title_label = Label(center_x, center_y - 120, "隐藏关卡完成!", color=GOLD, font_size=56, centered=True)
        title_label.render(screen)
        
        score_label = Label(center_x, center_y - 60, f"本关积分: {self.level_score}", color=YELLOW, font_size=36, centered=True)
        score_label.render(screen)
        
        total_label = Label(center_x, center_y - 20, f"总积分: {self.score}", color=WHITE, font_size=32, centered=True)
        total_label.render(screen)
        
        enemies_label = Label(center_x, center_y + 20, f"击败敌人: {self.enemies_defeated_this_level}", color=WHITE, font_size=28, centered=True)
        enemies_label.render(screen)
        
        items_label = Label(center_x, center_y + 50, f"收集道具: {self.items_collected_this_level}", color=WHITE, font_size=28, centered=True)
        items_label.render(screen)
        
        time_label = Label(center_x, center_y + 80, f"通关时间: {self.elapsed_time}秒", color=WHITE, font_size=28, centered=True)
        time_label.render(screen)
        
        if self.damage_taken_this_level == 0:
            perfect_label = Label(center_x, center_y + 110, "★ 完美通关! ★", color=GOLD, font_size=32, centered=True)
            perfect_label.render(screen)
        
        if self.level_num < 12:
            next_label = Label(center_x, center_y + 150, "按 N 进入下一关 | 按 Q 返回主菜单", color=GRAY, font_size=28, centered=True)
        else:
            next_label = Label(center_x, center_y + 150, "按 Q 返回主菜单", color=GRAY, font_size=28, centered=True)
        next_label.render(screen)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_n] and self.level_num < 12:
            self.game.current_level = self.level_num + 1
            GamePlayState(self.game).enter_state()
        elif keys[pygame.K_q]:
            self.exit_state()
