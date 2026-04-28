import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class PlayerStats:
    def __init__(self):
        self.level = 1
        self.experience = 0
        self.experience_to_next = self._calculate_exp_for_level(2)
        
        self.max_level = 10
        
        self.base_health = 100
        self.base_speed = 5
        self.base_jump_force = -14
        self.base_damage = 10
        
        self.health_bonus = 0
        self.speed_bonus = 0
        self.jump_bonus = 0
        self.damage_bonus = 0
        
        self.unlocked_characters = ["knight"]
        self.unlocked_levels = [1]
        self.unlocked_skins = {}
        
        self.total_enemies_defeated = 0
        self.total_items_collected = 0
        self.total_levels_completed = 0
        self.total_skills_used = 0
        self.total_damage_taken = 0
        self.total_perfect_runs = 0
        self.fastest_time = 999
        
        self.achievements = []
    
    def _calculate_exp_for_level(self, level):
        return 100 * (level - 1) + 50 * (level - 2) ** 2
    
    def add_experience(self, amount):
        self.experience += amount
        leveled_up = False
        
        while self.experience >= self.experience_to_next and self.level < self.max_level:
            self.experience -= self.experience_to_next
            self.level += 1
            self.experience_to_next = self._calculate_exp_for_level(self.level + 1)
            self._apply_level_up_bonuses()
            leveled_up = True
        
        return leveled_up
    
    def _apply_level_up_bonuses(self):
        self.health_bonus += 10
        self.speed_bonus += 0.2
        self.jump_bonus -= 0.5
        self.damage_bonus += 2
    
    def get_total_health(self):
        return self.base_health + self.health_bonus
    
    def get_total_speed(self):
        return self.base_speed + self.speed_bonus
    
    def get_total_jump_force(self):
        return self.base_jump_force + self.jump_bonus
    
    def get_total_damage(self):
        return self.base_damage + self.damage_bonus
    
    def unlock_character(self, character_type):
        if character_type not in self.unlocked_characters:
            self.unlocked_characters.append(character_type)
            return True
        return False
    
    def unlock_level(self, level_num):
        if level_num not in self.unlocked_levels:
            self.unlocked_levels.append(level_num)
            return True
        return False
    
    def unlock_skin(self, character_type, skin_name):
        if character_type not in self.unlocked_skins:
            self.unlocked_skins[character_type] = []
        if skin_name not in self.unlocked_skins[character_type]:
            self.unlocked_skins[character_type].append(skin_name)
            return True
        return False
    
    def record_enemy_defeat(self, count=1):
        self.total_enemies_defeated += count
        return self.add_experience(10 * count)
    
    def record_item_collect(self, count=1):
        self.total_items_collected += count
        return self.add_experience(5 * count)
    
    def record_level_complete(self, level_num, time_taken):
        self.total_levels_completed += 1
        self.unlock_level(level_num + 1)
        
        if time_taken < self.fastest_time:
            self.fastest_time = time_taken
        
        time_bonus = max(0, 100 - time_taken)
        return self.add_experience(50 + time_bonus)
    
    def record_skill_use(self, count=1):
        self.total_skills_used += count
        return self.add_experience(2 * count)
    
    def record_damage_taken(self, amount):
        self.total_damage_taken += amount
    
    def record_perfect_run(self):
        self.total_perfect_runs += 1
        return self.add_experience(100)
    
    def get_stats_dict(self):
        return {
            "enemies_defeated": self.total_enemies_defeated,
            "items_collected": self.total_items_collected,
            "levels_completed": self.total_levels_completed,
            "skills_used": self.total_skills_used,
            "damage_taken": self.total_damage_taken,
            "perfect_runs": self.total_perfect_runs,
            "fastest_time": self.fastest_time,
            "player_level": self.level
        }
    
    def load_from_data(self, data):
        self.level = data.get("player_level", 1)
        self.experience = data.get("player_experience", 0)
        self.experience_to_next = self._calculate_exp_for_level(self.level + 1)
        
        self.unlocked_characters = data.get("unlocked_characters", ["knight"])
        self.unlocked_levels = data.get("unlocked_levels", [1])
        self.unlocked_skins = data.get("unlocked_skins", {})
        
        stats = data.get("stats", {})
        self.total_enemies_defeated = stats.get("enemies_defeated", 0)
        self.total_items_collected = stats.get("items_collected", 0)
        self.total_levels_completed = stats.get("levels_completed", 0)
        self.total_skills_used = stats.get("skills_used", 0)
        self.total_damage_taken = stats.get("damage_taken", 0)
        self.total_perfect_runs = stats.get("perfect_runs", 0)
        self.fastest_time = stats.get("fastest_time", 999)
        
        for i in range(1, self.level):
            self._apply_level_up_bonuses()
