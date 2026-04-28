import json
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class SaveManager:
    def __init__(self, save_dir="saves"):
        self.save_dir = save_dir
        self.num_slots = 3
        self.current_slot = 0
        self._ensure_save_dir_exists()
    
    def _ensure_save_dir_exists(self):
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
    
    def _get_save_path(self, slot):
        return os.path.join(self.save_dir, f"save_slot_{slot}.json")
    
    def get_all_save_slots(self):
        slots = []
        for i in range(self.num_slots):
            save_path = self._get_save_path(i)
            if os.path.exists(save_path):
                try:
                    with open(save_path, "r") as f:
                        data = json.load(f)
                        slots.append({
                            "slot": i,
                            "exists": True,
                            "level": data.get("current_level", 1),
                            "score": data.get("total_score", 0),
                            "play_time": data.get("play_time", 0),
                            "last_played": data.get("last_played", "Unknown")
                        })
                except:
                    slots.append({"slot": i, "exists": False})
            else:
                slots.append({"slot": i, "exists": False})
        return slots
    
    def save_game(self, slot, game_data):
        save_path = self._get_save_path(slot)
        from datetime import datetime
        
        data = {
            "current_level": game_data.get("current_level", 1),
            "total_score": game_data.get("total_score", 0),
            "player_level": game_data.get("player_level", 1),
            "player_experience": game_data.get("player_experience", 0),
            "character_type": game_data.get("character_type", "knight"),
            "difficulty": game_data.get("difficulty", "normal"),
            "unlocked_characters": game_data.get("unlocked_characters", ["knight"]),
            "unlocked_levels": game_data.get("unlocked_levels", [1]),
            "unlocked_achievements": game_data.get("unlocked_achievements", []),
            "stats": game_data.get("stats", {
                "enemies_defeated": 0,
                "items_collected": 0,
                "levels_completed": 0,
                "skills_used": 0,
                "damage_taken": 0,
                "perfect_runs": 0
            }),
            "high_scores": game_data.get("high_scores", {}),
            "play_time": game_data.get("play_time", 0),
            "last_played": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "version": 1
        }
        
        with open(save_path, "w") as f:
            json.dump(data, f, indent=2)
        
        self.current_slot = slot
    
    def load_game(self, slot):
        save_path = self._get_save_path(slot)
        if not os.path.exists(save_path):
            return None
        
        try:
            with open(save_path, "r") as f:
                data = json.load(f)
                self.current_slot = slot
                return data
        except:
            return None
    
    def delete_save(self, slot):
        save_path = self._get_save_path(slot)
        if os.path.exists(save_path):
            os.remove(save_path)
    
    def quick_save(self, game_data):
        if self.current_slot is not None:
            self.save_game(self.current_slot, game_data)
    
    def auto_save(self, game_data, interval_minutes=5):
        pass


class AchievementManager:
    def __init__(self):
        self.achievements = self._load_default_achievements()
        self.unlocked_achievements = []
    
    def _load_default_achievements(self):
        return {
            "first_level": {
                "name": "初次冒险",
                "description": "完成第一个关卡",
                "unlocked": False,
                "reward": "解锁弓箭手角色",
                "icon": "star",
                "condition": lambda stats: stats.get("levels_completed", 0) >= 1
            },
            "collect_10_items": {
                "name": "收集达人",
                "description": "收集10个道具",
                "unlocked": False,
                "reward": "获得1000额外积分",
                "icon": "crown",
                "condition": lambda stats: stats.get("items_collected", 0) >= 10
            },
            "defeat_20_enemies": {
                "name": "战斗大师",
                "description": "击败20个敌人",
                "unlocked": False,
                "reward": "解锁法师角色",
                "icon": "sword",
                "condition": lambda stats: stats.get("enemies_defeated", 0) >= 20
            },
            "no_damage_level": {
                "name": "完美闪避",
                "description": "无伤完成一个关卡",
                "unlocked": False,
                "reward": "解锁隐藏关卡",
                "icon": "shield",
                "condition": lambda stats: stats.get("perfect_runs", 0) >= 1
            },
            "complete_all_levels": {
                "name": "冒险英雄",
                "description": "完成所有10个主关卡",
                "unlocked": False,
                "reward": "解锁忍者角色",
                "icon": "crown",
                "condition": lambda stats: stats.get("levels_completed", 0) >= 10
            },
            "speed_run": {
                "name": "速度之王",
                "description": "在60秒内完成任意关卡",
                "unlocked": False,
                "reward": "获得金色皮肤",
                "icon": "lightning",
                "condition": lambda stats: stats.get("fastest_time", 999) <= 60
            },
            "max_level": {
                "name": "满级达人",
                "description": "角色达到最高等级",
                "unlocked": False,
                "reward": "解锁所有成就",
                "icon": "diamond",
                "condition": lambda stats: stats.get("player_level", 1) >= 10
            },
            "use_skill_50_times": {
                "name": "技能大师",
                "description": "使用技能50次",
                "unlocked": False,
                "reward": "技能冷却时间减少20%",
                "icon": "magic",
                "condition": lambda stats: stats.get("skills_used", 0) >= 50
            },
            "defeat_100_enemies": {
                "name": "杀戮机器",
                "description": "击败100个敌人",
                "unlocked": False,
                "reward": "伤害+10%",
                "icon": "skull",
                "condition": lambda stats: stats.get("enemies_defeated", 0) >= 100
            },
            "collect_50_items": {
                "name": "宝藏猎人",
                "description": "收集50个道具",
                "unlocked": False,
                "reward": "道具出现率+20%",
                "icon": "gem",
                "condition": lambda stats: stats.get("items_collected", 0) >= 50
            }
        }
    
    def check_achievements(self, stats):
        new_unlocks = []
        
        for achievement_id, achievement in self.achievements.items():
            if not achievement["unlocked"]:
                if achievement["condition"](stats):
                    achievement["unlocked"] = True
                    self.unlocked_achievements.append(achievement_id)
                    new_unlocks.append(achievement_id)
        
        return new_unlocks
    
    def unlock_achievement(self, achievement_id):
        if achievement_id in self.achievements:
            self.achievements[achievement_id]["unlocked"] = True
            if achievement_id not in self.unlocked_achievements:
                self.unlocked_achievements.append(achievement_id)
    
    def get_unlocked_achievements(self):
        return [aid for aid, ach in self.achievements.items() if ach["unlocked"]]
    
    def get_locked_achievements(self):
        return [aid for aid, ach in self.achievements.items() if not ach["unlocked"]]
    
    def load_achievements(self, unlocked_list):
        for aid in unlocked_list:
            if aid in self.achievements:
                self.achievements[aid]["unlocked"] = True
                if aid not in self.unlocked_achievements:
                    self.unlocked_achievements.append(aid)


class LeaderboardManager:
    def __init__(self, leaderboard_file="leaderboard.json"):
        self.leaderboard_file = leaderboard_file
        self.leaderboards = self._load_leaderboards()
    
    def _load_leaderboards(self):
        if os.path.exists(self.leaderboard_file):
            try:
                with open(self.leaderboard_file, "r") as f:
                    return json.load(f)
            except:
                return {
                    "total_score": [],
                    "fastest_time": [],
                    "per_level": {}
                }
        return {
            "total_score": [],
            "fastest_time": [],
            "per_level": {}
        }
    
    def _save_leaderboards(self):
        with open(self.leaderboard_file, "w") as f:
            json.dump(self.leaderboards, f, indent=2)
    
    def add_score(self, player_name, score, level=1, time_taken=0):
        entry = {
            "name": player_name,
            "score": score,
            "level": level,
            "time": time_taken,
            "date": self._get_current_date()
        }
        
        self.leaderboards["total_score"].append(entry)
        self.leaderboards["total_score"].sort(key=lambda x: x["score"], reverse=True)
        self.leaderboards["total_score"] = self.leaderboards["total_score"][:10]
        
        if str(level) not in self.leaderboards["per_level"]:
            self.leaderboards["per_level"][str(level)] = []
        
        self.leaderboards["per_level"][str(level)].append(entry)
        self.leaderboards["per_level"][str(level)].sort(key=lambda x: x["score"], reverse=True)
        self.leaderboards["per_level"][str(level)] = self.leaderboards["per_level"][str(level)][:10]
        
        if time_taken > 0:
            time_entry = entry.copy()
            time_entry["time_taken"] = time_taken
            self.leaderboards["fastest_time"].append(time_entry)
            self.leaderboards["fastest_time"].sort(key=lambda x: x["time_taken"])
            self.leaderboards["fastest_time"] = self.leaderboards["fastest_time"][:10]
        
        self._save_leaderboards()
    
    def _get_current_date(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d")
    
    def get_top_scores(self, category="total_score", count=10):
        if category == "total_score":
            return self.leaderboards.get("total_score", [])[:count]
        elif category == "fastest_time":
            return self.leaderboards.get("fastest_time", [])[:count]
        return []
    
    def get_level_leaderboard(self, level, count=10):
        return self.leaderboards.get("per_level", {}).get(str(level), [])[:count]
    
    def clear_leaderboard(self):
        self.leaderboards = {
            "total_score": [],
            "fastest_time": [],
            "per_level": {}
        }
        self._save_leaderboards()
