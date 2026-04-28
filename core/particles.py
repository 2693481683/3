import pygame
import random
import sys
import os
import math
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Particle:
    def __init__(self, x, y, color, velocity_x, velocity_y, lifetime, size, gravity=0.2):
        self.x = x
        self.y = y
        self.color = color
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size
        self.gravity = gravity
        self.active = True
    
    def update(self):
        if not self.active:
            return
        
        self.x += self.velocity_x
        self.y += self.velocity_y
        self.velocity_y += self.gravity
        self.lifetime -= 1
        
        if self.lifetime <= 0:
            self.active = False
    
    def render(self, screen):
        if not self.active:
            return
        
        alpha = int((self.lifetime / self.max_lifetime) * 255)
        if len(self.color) == 3:
            color = (*self.color, alpha)
        else:
            color = self.color
        
        surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.rect(surface, color, (0, 0, self.size, self.size))
        screen.blit(surface, (int(self.x), int(self.y)))


class ParticleSystem:
    def __init__(self):
        self.particles = []
    
    def create_impact_particles(self, x, y, color, count=10):
        for _ in range(count):
            velocity_x = random.uniform(-3, 3)
            velocity_y = random.uniform(-5, -1)
            lifetime = random.randint(20, 40)
            size = random.randint(3, 6)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size)
            self.particles.append(particle)
    
    def create_death_particles(self, x, y, color, count=20):
        for _ in range(count):
            velocity_x = random.uniform(-5, 5)
            velocity_y = random.uniform(-8, -2)
            lifetime = random.randint(30, 60)
            size = random.randint(4, 8)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size)
            self.particles.append(particle)
    
    def create_collect_particles(self, x, y, color, count=15):
        for _ in range(count):
            angle = random.uniform(0, 6.28)
            speed = random.uniform(1, 4)
            velocity_x = math.cos(angle) * speed
            velocity_y = math.sin(angle) * speed
            lifetime = random.randint(25, 50)
            size = random.randint(3, 6)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size, gravity=0)
            self.particles.append(particle)
    
    def create_skill_particles(self, x, y, color, count=25):
        for _ in range(count):
            angle = random.uniform(0, 6.28)
            speed = random.uniform(2, 5)
            velocity_x = math.cos(angle) * speed
            velocity_y = math.sin(angle) * speed - 2
            lifetime = random.randint(40, 70)
            size = random.randint(4, 8)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size)
            self.particles.append(particle)
    
    def create_jump_particles(self, x, y, color, count=8):
        for _ in range(count):
            velocity_x = random.uniform(-2, 2)
            velocity_y = random.uniform(-2, 0)
            lifetime = random.randint(15, 25)
            size = random.randint(2, 4)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size, gravity=0.1)
            self.particles.append(particle)
    
    def create_walk_particles(self, x, y, color, count=3):
        for _ in range(count):
            velocity_x = random.uniform(-1, 1)
            velocity_y = random.uniform(-1, 0)
            lifetime = random.randint(10, 20)
            size = random.randint(1, 3)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size, gravity=0.05)
            self.particles.append(particle)
    
    def create_shield_particles(self, x, y, radius, color, count=12):
        import math
        for i in range(count):
            angle = i * (2 * math.pi / count)
            velocity_x = math.cos(angle) * 2
            velocity_y = math.sin(angle) * 2
            particle_x = x + radius * math.cos(angle)
            particle_y = y + radius * math.sin(angle)
            lifetime = random.randint(20, 40)
            size = random.randint(3, 5)
            particle = Particle(particle_x, particle_y, color, velocity_x * 0.3, velocity_y * 0.3, lifetime, size, gravity=0)
            self.particles.append(particle)
    
    def create_transition_particles(self, color, count=100):
        for _ in range(count):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            velocity_x = random.uniform(-3, 3)
            velocity_y = random.uniform(-3, 3)
            lifetime = random.randint(30, 60)
            size = random.randint(4, 10)
            particle = Particle(x, y, color, velocity_x, velocity_y, lifetime, size, gravity=0)
            self.particles.append(particle)
    
    def update(self):
        self.particles = [p for p in self.particles if p.active]
        for particle in self.particles:
            particle.update()
    
    def render(self, screen):
        for particle in self.particles:
            particle.render(screen)
    
    def clear(self):
        self.particles = []
