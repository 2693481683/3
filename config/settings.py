SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640
FPS = 60
TILE_SIZE = 64

PLAYER_BASE_SPEED = 5
PLAYER_BASE_JUMP_FORCE = -14
GRAVITY = 0.7
MAX_FALL_SPEED = 15

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
ORANGE = (255, 165, 0)
LIGHT_GREEN = (144, 238, 144)
DARK_GREEN = (0, 100, 0)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
GOLD = (255, 215, 0)
DARK_BLUE = (0, 0, 139)
LIGHT_BLUE = (173, 216, 230)
DARK_BROWN = (101, 67, 33)
SAND_COLOR = (244, 164, 96)
CASTLE_GRAY = (169, 169, 169)

BACKGROUND_COLOR = (135, 206, 235)
PLAYER_COLOR = BLUE
PLATFORM_COLOR = BROWN
ENEMY_COLOR = RED
ITEM_COLOR = GREEN
GOAL_COLOR = YELLOW

SKILL_COOLDOWNS = {
    "speed": 10000,
    "shield": 15000,
    "attack": 8000,
    "dash": 6000
}

DIFFICULTY_SETTINGS = {
    "easy": {
        "enemy_speed": 0.5,
        "enemy_damage": 10,
        "gravity": 0.6,
        "player_speed": 6,
        "jump_force": -15
    },
    "normal": {
        "enemy_speed": 1.0,
        "enemy_damage": 20,
        "gravity": 0.7,
        "player_speed": 5,
        "jump_force": -14
    },
    "hard": {
        "enemy_speed": 1.5,
        "enemy_damage": 35,
        "gravity": 0.8,
        "player_speed": 4.5,
        "jump_force": -13
    }
}

CHARACTERS = {
    "knight": {
        "name": "骑士",
        "description": "平衡型角色，适合新手",
        "unlocked": True,
        "skill": "shield",
        "skill_name": "护盾",
        "skill_description": "激活后5秒内免疫伤害",
        "base_health": 100,
        "base_speed": 5,
        "base_jump": -14,
        "color": BLUE,
        "unlock_condition": "初始解锁"
    },
    "archer": {
        "name": "弓箭手",
        "description": "远程攻击型，速度快",
        "unlocked": False,
        "skill": "attack",
        "skill_name": "远程射击",
        "skill_description": "发射箭矢攻击敌人",
        "base_health": 80,
        "base_speed": 6,
        "base_jump": -15,
        "color": GREEN,
        "unlock_condition": "通关第3关解锁"
    },
    "mage": {
        "name": "法师",
        "description": "魔法型，可加速移动",
        "unlocked": False,
        "skill": "speed",
        "skill_name": "加速术",
        "skill_description": "3秒内移动速度翻倍",
        "base_health": 70,
        "base_speed": 5.5,
        "base_jump": -14.5,
        "color": PURPLE,
        "unlock_condition": "通关第5关解锁"
    },
    "ninja": {
        "name": "忍者",
        "description": "敏捷型，可冲刺",
        "unlocked": False,
        "skill": "dash",
        "skill_name": "瞬间移动",
        "skill_description": "向当前方向快速冲刺",
        "base_health": 75,
        "base_speed": 7,
        "base_jump": -16,
        "color": GRAY,
        "unlock_condition": "通关第8关解锁"
    }
}

THEMES = {
    "forest": {
        "name": "神秘森林",
        "background": (34, 139, 34),
        "sky_color": (135, 206, 235),
        "platform_color": DARK_BROWN,
        "grass_color": DARK_GREEN,
        "enemy_color": RED,
        "decoration": "trees"
    },
    "desert": {
        "name": "炎热沙漠",
        "background": (244, 164, 96),
        "sky_color": (255, 200, 100),
        "platform_color": SAND_COLOR,
        "grass_color": GOLD,
        "enemy_color": ORANGE,
        "decoration": "cactus"
    },
    "castle": {
        "name": "暗黑城堡",
        "background": (70, 70, 70),
        "sky_color": (40, 40, 80),
        "platform_color": CASTLE_GRAY,
        "grass_color": PURPLE,
        "enemy_color": DARK_BLUE,
        "decoration": "torch"
    }
}

LEVEL_THEMES = {
    1: "forest",
    2: "forest",
    3: "forest",
    4: "desert",
    5: "desert",
    6: "desert",
    7: "castle",
    8: "castle",
    9: "castle",
    10: "castle",
    11: "forest",
    12: "castle"
}

HIDDEN_LEVELS = {
    11: {
        "name": "神秘森林深处",
        "unlock_condition": "在第3关收集所有隐藏金币",
        "theme": "forest"
    },
    12: {
        "name": "城堡地牢",
        "unlock_condition": "无伤通关第8关",
        "theme": "castle"
    }
}

ACHIEVEMENTS = {
    "first_level": {
        "name": "初次冒险",
        "description": "完成第一个关卡",
        "unlocked": False,
        "reward": "解锁弓箭手角色",
        "icon": "star"
    },
    "collect_10_items": {
        "name": "收集达人",
        "description": "收集10个道具",
        "unlocked": False,
        "reward": "获得1000额外积分",
        "icon": "crown"
    },
    "defeat_20_enemies": {
        "name": "战斗大师",
        "description": "击败20个敌人",
        "unlocked": False,
        "reward": "解锁法师角色",
        "icon": "sword"
    },
    "no_damage_level": {
        "name": "完美闪避",
        "description": "无伤完成一个关卡",
        "unlocked": False,
        "reward": "解锁隐藏关卡",
        "icon": "shield"
    },
    "complete_all_levels": {
        "name": "冒险英雄",
        "description": "完成所有10个主关卡",
        "unlocked": False,
        "reward": "解锁忍者角色",
        "icon": "crown"
    },
    "speed_run": {
        "name": "速度之王",
        "description": "在60秒内完成任意关卡",
        "unlocked": False,
        "reward": "获得金色皮肤",
        "icon": "lightning"
    },
    "max_level": {
        "name": "满级达人",
        "description": "角色达到最高等级",
        "unlocked": False,
        "reward": "解锁所有成就",
        "icon": "diamond"
    },
    "use_skill_50_times": {
        "name": "技能大师",
        "description": "使用技能50次",
        "unlocked": False,
        "reward": "技能冷却时间减少20%",
        "icon": "magic"
    }
}
