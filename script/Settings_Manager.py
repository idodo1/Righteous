# settings.py
import json
import os
import pygame
from Global_State import size

DATA_DIR = "data"
SETTINGS_FILE = os.path.join(DATA_DIR, "settings.json")

class Settings:
    def __init__(self):
        # ברירת מחדל
        self.key_map = {
            'left': pygame.K_a,
            'right': pygame.K_d,
            'jump': pygame.K_SPACE,
            'settings': pygame.K_ESCAPE
        }
        os.makedirs(DATA_DIR, exist_ok=True)
        self.load()

    def load(self):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            # הקפדה שקודים נשמרו כאריתמטיים
            for k,v in data.items():
                self.key_map[k] = int(v)
        except FileNotFoundError:
            self.save()  # יוצר קובץ ברירת מחדל
        except Exception as e:
            print("Failed to load settings:", e)

    def save(self):
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(self.key_map, f)
        except Exception as e:
            print("Failed to save settings:", e)

    def change_key(self, action, new_key):
        self.key_map[action] = new_key
        self.save()

    def get_key(self, action):
        return self.key_map.get(action, None)


# ---- GUI קטן לכפתורים (ניתן לייבא מהקובץ הקודם או להשתמש בזה) ----
class Button:
    def __init__(self, text, pos, action):
        self.text = text
        self.pos = pos
        self.action = action
        self.rect = pygame.Rect(pos[0], pos[1], 420, 50)
        self.color = (200, 200, 200)

    def draw(self, screen, font):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surface = font.render(self.text, True, (0, 0, 0))
        screen.blit(text_surface, (self.pos[0] + 10, self.pos[1] + 5))

    def is_hovered(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

def create_buttons(settings):
    font = pygame.font.SysFont(None, 36)
    buttons = [
        Button(f'Left: {pygame.key.name(settings.get_key("left"))}', (size[0] / 25, size[1] / 10.8), 'left'),
        Button(f'Right: {pygame.key.name(settings.get_key("right"))}', (size[0] / 25, size[1] / 6), 'right'),
        Button(f'Jump: {pygame.key.name(settings.get_key("jump"))}', (size[0] / 25, size[1] / 4.153846153846154), 'jump'),
        Button(f'Settings: {pygame.key.name(settings.get_key("settings"))}', (size[0] / 25, size[1] / 3.176470588235294), 'settings')
    ]
    return buttons

def update_buttons_labels(buttons, settings):
    for b in buttons:
        b.text = f'{b.action.capitalize()}: {pygame.key.name(settings.get_key(b.action))}'

def handle_events(event, buttons, settings, changing_key):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        mouse_pos = event.pos
        for button in buttons:
            if button.is_hovered(mouse_pos):
                changing_key = button
                button.color = (150, 150, 150)

    elif event.type == pygame.KEYDOWN and changing_key:
        settings.change_key(changing_key.action, event.key)
        changing_key.color = (200, 200, 200)
        changing_key = None
        update_buttons_labels(buttons, settings)

    return changing_key

def draw_buttons(screen, buttons, font):
    for button in buttons:
        button.draw(screen, font)
