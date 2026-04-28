import pygame
import os


class AudioManager:
    def __init__(self):
        pygame.mixer.init()
        
        self.sounds = {}
        self.music_playing = False
        self.current_music = None
        self.sound_volume = 0.7
        self.music_volume = 0.5
        
        self._create_sound_objects()
    
    def _create_sound_objects(self):
        self.sounds = {
            "jump": self._create_placeholder_sound(440, 0.1),
            "land": self._create_placeholder_sound(220, 0.05),
            "collect": self._create_placeholder_sound(880, 0.15),
            "hurt": self._create_placeholder_sound(150, 0.2),
            "enemy_death": self._create_placeholder_sound(300, 0.1, decreasing=True),
            "player_death": self._create_placeholder_sound(100, 0.3, decreasing=True),
            "skill_activate": self._create_placeholder_sound(660, 0.2),
            "level_complete": self._create_placeholder_sound(523, 0.3),
            "menu_select": self._create_placeholder_sound(330, 0.05),
            "menu_confirm": self._create_placeholder_sound(440, 0.1),
            "attack": self._create_placeholder_sound(200, 0.1),
            "projectile": self._create_placeholder_sound(500, 0.08),
            "shield_break": self._create_placeholder_sound(180, 0.2),
            "dash": self._create_placeholder_sound(400, 0.1)
        }
    
    def _create_placeholder_sound(self, frequency, duration, decreasing=False):
        import numpy as np
        
        sample_rate = 44100
        n_samples = int(round(duration * sample_rate))
        
        buf = np.zeros((n_samples, 2), dtype=np.int16)
        
        for i in range(n_samples):
            t = float(i) / sample_rate
            if decreasing:
                amplitude = int(32767 * (1 - float(i) / n_samples))
            else:
                amplitude = int(32767 * 0.5)
            
            value = int(amplitude * np.sin(2 * np.pi * frequency * t))
            buf[i][0] = value
            buf[i][1] = value
        
        sound = pygame.sndarray.make_sound(buf)
        sound.set_volume(self.sound_volume)
        return sound
    
    def play_sound(self, sound_name):
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass
    
    def stop_sound(self, sound_name):
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].stop()
            except:
                pass
    
    def play_background_music(self, theme="forest"):
        self._create_background_music(theme)
    
    def _create_background_music(self, theme):
        import numpy as np
        
        sample_rate = 44100
        duration = 10
        
        if theme == "forest":
            frequencies = [261.63, 293.66, 329.63, 349.23]
        elif theme == "desert":
            frequencies = [220.00, 246.94, 261.63, 293.66]
        elif theme == "castle":
            frequencies = [196.00, 220.00, 233.08, 246.94]
        else:
            frequencies = [261.63, 293.66, 329.63, 349.23]
        
        n_samples = int(round(duration * sample_rate))
        buf = np.zeros((n_samples, 2), dtype=np.int16)
        
        for i in range(n_samples):
            t = float(i) / sample_rate
            note_index = int(t * 2) % len(frequencies)
            freq = frequencies[note_index]
            
            amplitude = int(8000 * np.exp(-(t * 2 - int(t * 2))))
            
            value = int(amplitude * np.sin(2 * np.pi * freq * t))
            buf[i][0] = value
            buf[i][1] = value
        
        sound = pygame.sndarray.make_sound(buf)
        sound.set_volume(self.music_volume)
        sound.play(-1)
        
        self.current_music = theme
        self.music_playing = True
    
    def stop_background_music(self):
        pygame.mixer.stop()
        self.music_playing = False
    
    def set_sound_volume(self, volume):
        self.sound_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sound_volume)
    
    def set_music_volume(self, volume):
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
    
    def toggle_mute(self):
        if self.sound_volume > 0:
            self.previous_sound_volume = self.sound_volume
            self.previous_music_volume = self.music_volume
            self.set_sound_volume(0)
            self.set_music_volume(0)
        else:
            self.set_sound_volume(getattr(self, 'previous_sound_volume', 0.7))
            self.set_music_volume(getattr(self, 'previous_music_volume', 0.5))
