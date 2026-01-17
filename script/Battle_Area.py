import pygame
import time
import math
import random
from Global_State import information_sharing,screen,size, screen_info

pygame.init()

clock = pygame.time.Clock()

shop_background = pygame.transform.scale(pygame.image.load("Photos\\battles\\main_picture.png"), (size[0],size[1]))

Tallit_button = pygame.image.load("Photos\\Shop\\Battle\\buttons\\Button_Tallit.png").convert_alpha()
Size_Tallit_button = Tallit_button.get_size()

Button_prayer = pygame.image.load("Photos\\Shop\\Battle\\buttons\\Button_prayer.png").convert_alpha()
Size_Button_prayer = Button_prayer.get_size()

Button_supervision_from_above = pygame.image.load("Photos\\Shop\\Battle\\buttons\\supervision_from_above.png").convert_alpha()
Size_Button_supervision_from_above = Button_supervision_from_above.get_size()

mondo_image = pygame.image.load("Photos\\Shop\\Battle\\monsters\\mondo\\mondo.png").convert_alpha()
mondo_image_pos = (size[0] - mondo_image.get_width(), size[1] - mondo_image.get_height())
Toffee_candy_blue = pygame.transform.scale(pygame.image.load("Photos\\battles\\bullets\\Toffee_candy_blue.png").convert_alpha(), (size[0] / 30, size[1] / 20))
Toffee_candy_red = pygame.transform.scale(pygame.image.load("Photos\\battles\\bullets\\Toffee_candy_red.png").convert_alpha(), (size[0] / 30, size[1] / 20))

Mondo_battle = pygame.transform.scale(pygame.image.load("Photos\\battles\\Mondo_battle\\main_picture_Mondo.png"), (size[0],size[1]))

drawing_above = pygame.transform.scale(pygame.image.load("Photos\\battles\\Mondo_battle\\drawing_above.png").convert_alpha(), (size[0],size[1]))

player_win = pygame.transform.scale(pygame.image.load("Photos\\battles\\Mondo_battle\\player_win.png").convert_alpha(), (size[0],size[1]))
mondo_win = pygame.transform.scale(pygame.image.load("Photos\\battles\\Mondo_battle\\mondo_win.png").convert_alpha(), (size[0],size[1]))

baby_standing = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\baby_level_1\\standing_baby.png").convert_alpha(), (size[0] / 5, size[1] / 3.5))
baby_standing_pos = (size[0] - mondo_image.get_width(), 0)

Loading_Mondo_once = True
end_screen_start_time = None
End_screen_time = None

mondos = []

Fps_limit = 144
speed = Fps_limit / (Fps_limit / 10)

def is_mouse_over_image(image, image_pos, mouse_clicked):
    mouse_pos = pygame.mouse.get_pos()
    x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

    if 0 <= x < image.get_width() and 0 <= y < image.get_height():
        alpha = image.get_at((x, y)).a
        if mouse_clicked:
            return alpha != 0
    return False

class Fight:
    def __init__(self):
        self.Buttons_available = []

        self.List_upgrades = [
            ["Righteous_boy", "righteous", "Rabbi"],
            ["Upgrade_speed", "life_upgrade", "gun"],
            ["Tallit", "prayer", "supervision_from_above"]
        ]

        self.Fight_With_mondo = False
        self.Fight_With_baby_boss = False

    def check_click_on_images(self, mouse_clicked, righteous):
        if is_mouse_over_image(mondo_image, mondo_image_pos, mouse_clicked) and len(self.Buttons_available) >= 1 and self.List_upgrades[2][0] in self.Buttons_available[0]:
            self.Fight_With_mondo = True
        elif is_mouse_over_image(baby_standing, baby_standing_pos, mouse_clicked) and len(self.Buttons_available) >= 1 and self.List_upgrades[2][0] in self.Buttons_available[0]:
            self.Fight_With_baby_boss = True
            information_sharing.Fight_With_baby_boss = True
            righteous.Battle_complex = False
            righteous.position = [0, (size[1] - righteous.Size_Righteous[1] ) / 2 ]

    def Upgrades_Buttons_available(self,mouse_clicked , righteous):
        with open("data\\upgrades\\page_3\\all_the_upgrades.txt", "r") as f:
            self.Buttons_available = f.read().splitlines()
        self.check_click_on_images(mouse_clicked, righteous)

    def Fight_display(self):
        if not(self.Fight_With_mondo):
            screen.blit(shop_background, (0, 0))
            screen.blit(mondo_image, mondo_image_pos)
            screen.blit(baby_standing, baby_standing_pos)

        if len(self.Buttons_available) > 0 and self.List_upgrades[2][0] == self.Buttons_available[0]:
            screen.blit(Tallit_button, (0, screen_info.current_h - Size_Tallit_button[1]))

        if len(self.Buttons_available) > 1 and self.List_upgrades[2][1] == self.Buttons_available[1]:
            screen.blit(Button_prayer, (0, screen_info.current_h - Size_Button_prayer[1] - Size_Tallit_button[1] / 1.2))

        if len(self.Buttons_available) > 2 and self.List_upgrades[2][2] == self.Buttons_available[2]:
            screen.blit(Button_supervision_from_above, (0, screen_info.current_h - Size_Button_prayer[1] - Size_Tallit_button[1] - Size_Button_supervision_from_above[1] / 1.5))


    def main(self,righteous,mouse_clicked,Shop):
        self.Upgrades_Buttons_available(mouse_clicked , righteous)
        self.Fight_display()
        righteous.righteous_move(Shop,righteous,self)


class Bullet:
    def __init__(self, x, y, target):
        self.x = x
        self.y = y
        self.target = target
        self.speed = 4
        self.angle = math.atan2(target[1] - y, target[0] - x)
        self.vx = self.speed * math.cos(self.angle)
        self.vy = self.speed * math.sin(self.angle)
        self.toffee_image = random.choice([Toffee_candy_blue, Toffee_candy_red])

    def move(self):
        self.x += self.vx
        self.y += self.vy

    def off_screen(self):
        return self.x < 0 or self.x > size[0] or self.y < 0 or self.y > size[1]

    def draw(self, screen):
        screen.blit(self.toffee_image, (int(self.x), int(self.y)))

    def check_collision(self, righteous):
        rx, ry = righteous.position
        rw, rh = righteous.Size_Righteous

        if rx < self.x < rx + rw and ry < self.y < ry + rh:
            bullet_surface = self.toffee_image
            bullet_width, bullet_height = bullet_surface.get_size()

            for bullet_pixel_x in range(bullet_width):
                for bullet_pixel_y in range(bullet_height):
                    alpha_bullet = bullet_surface.get_at((bullet_pixel_x, bullet_pixel_y)).a
                    
                    if alpha_bullet != 0:  
                        collision_x = int(self.x - rx) + bullet_pixel_x
                        collision_y = int(self.y - ry) + bullet_pixel_y

                        # בדיקה אם המיקום נמצא בטווח של הצדיק
                        if 0 <= collision_x < righteous.Image.get_width() and 0 <= collision_y < righteous.Image.get_height():
                            alpha_righteous = righteous.Image.get_at((collision_x, collision_y)).a
                            if alpha_righteous != 0:
                                return True
        return False

class Mondo:
    def __init__(self, position,photo_scaled):
        self.health = 10
        self.max_health = 10
        self.position = position
        self.health_bar_y = 10
        self.image = mondo_image
        self.photo_scaled = photo_scaled
        self.mondo_disable = False
        self.Size_Mondo = mondo_image.get_size()

        self.Tallit_button_Click = False
        
        self.bullets = []
        self.Buttons_available = []
        self.List_upgrades = [
            ["Righteous_boy", "righteous", "Rabbi"],
            ["Upgrade_speed", "life_upgrade", "gun"],
            ["Tallit", "prayer", "supervision_from_above"]
        ]
        self.last_shot_time = time.time()

    def draw_health_bar(self, screen):
        bar_width = self.Size_Mondo[0] * 0.5
        bar_height = 6
        bar_x = self.position[0] + (self.Size_Mondo[0] - bar_width) / 2
        bar_y = self.position[1] + size[1] / self.health_bar_y

        health_ratio = self.health / self.max_health

        bg_color = (255, 0, 0)
        fg_color = (0, 255, 0)

        pygame.draw.rect(screen, bg_color, (bar_x, bar_y, bar_width, bar_height))

        pygame.draw.rect(screen, fg_color, (bar_x, bar_y, bar_width * health_ratio, bar_height))

    def is_mouse_over(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        return (self.position[0] <= mouse_x <= self.position[0] + self.Size_Mondo[0] and
                self.position[1] <= mouse_y <= self.position[1] + self.Size_Mondo[1])

    def shoot(self, target,righteous):
        current_time = time.time()
        if current_time - self.last_shot_time >= 2:
            # חישוב מרכז המטרה
            target_center_x = target[0] + righteous.Size_Righteous[0] / 2
            target_center_y = target[1] + righteous.Size_Righteous[1] / 2
            
            bullet = Bullet(self.position[0] + self.Size_Mondo[0] / 2, self.position[1] + self.Size_Mondo[1] / 2, (target_center_x, target_center_y))
            self.bullets.append(bullet)
            self.last_shot_time = current_time

    def update_bullets(self, righteous):
        for bullet in self.bullets:
            bullet.move()
            if bullet.off_screen():
                self.bullets.remove(bullet)
            elif bullet.check_collision(righteous):
                self.bullets.remove(bullet)
                righteous.health -= 1

    def draw_bullets(self, screen):
        for bullet in self.bullets:
            bullet.draw(screen)

    def shooting(self, righteous):
        self.shoot(righteous.position,righteous)
        self.update_bullets(righteous)
        self.draw_bullets(screen)
        
    def Upgrades_Buttons_available(self):
        with open("data\\upgrades\\page_3\\all_the_upgrades.txt", "r") as f:
            self.Buttons_available = f.read().splitlines()
        
    def Draw(self,mouse_clicked):
        screen.blit(self.photo_scaled, self.position)

        if self.is_mouse_over():
            self.draw_health_bar(screen)

        if not (len(mondos) == 1):
            screen.blit(drawing_above, (0,0))

        if len(self.Buttons_available) > 0 and self.List_upgrades[2][0] == self.Buttons_available[0]:
            screen.blit(Tallit_button, (0, screen_info.current_h - Size_Tallit_button[1]))
            self.Tallit_button_Click = is_mouse_over_image(Tallit_button,(0, screen_info.current_h - Size_Tallit_button[1]),mouse_clicked)

    def Update(self,mouse_clicked,righteous):
        if not self.mondo_disable:
            self.Upgrades_Buttons_available()
            self.Draw(mouse_clicked)
            self.shooting(righteous)

def End_screen_win_righteous(righteous,Fight):
    screen.blit(Mondo_battle, (0, 0))
    screen.blit(player_win,(0,0))
    righteous.health = 10

    screen.blit(righteous.Image, righteous.position)
    righteous.position[0] -= speed
    righteous.area_check(Fight)

    pygame.display.flip()

def End_screen_win_mondo(righteous,Fight):
    screen.blit(Mondo_battle, (0, 0))
    screen.blit(mondo_win, (0, 0))

    righteous.health = 10

    screen.blit(righteous.Image, righteous.position)
    righteous.position[0] += speed
    righteous.area_check(Fight)

    pygame.display.flip()

def spawn_one_mondo(position,photo_scaled,Num_create):
    new_mondo = Mondo(position,photo_scaled)
    if Num_create == 0:
        new_mondo.health_bar_y = 12
    elif Num_create == 1:
        new_mondo.health_bar_y = 14
    elif Num_create == 2:
        new_mondo.health_bar_y = 14
    elif Num_create == 3:
        new_mondo.health_bar_y = 12
    if Num_create == 2:
        new_mondo.mondo_disable = True
        new_mondo.health = 30
        new_mondo.max_health = 30
    mondos.append(new_mondo)

def New_Coin_num(righteous):
    Coin_num_file = open("data\\coin_num.txt", "w")
    Coin_num_file.write(str(int(righteous.Coin_num_real)))
    Coin_num_file.close()

def main_spawn_mondo(righteous, mouse_clicked, Fight,Shop):
    global Loading_Mondo_once
    global end_screen_start_time 
    global End_screen_time

    screen.blit(Mondo_battle, (0, 0))
    if len(mondos) < 4 and Loading_Mondo_once:
        Loading_Mondo_once = False
        righteous.position[1] = size[1] - righteous.Size_Righteous[1]
        mondos.clear()
        for i in range(5):
            scale_factor = 1 - (i - 1) * 0.1
            if i == 1:
                scale_factor = 1 - (3 - 1) * 0.1
            elif i == 4:
                scale_factor = 1 - (1 - 1) * 0.1

            photo_scaled = pygame.transform.scale(
                mondo_image,
                (int(mondo_image.get_width() * scale_factor),
                 int(mondo_image.get_height() * scale_factor))
            )
            x_pos = (size[0] / 5) * i
            if i == 2:
                x_pos = (size[0] / 5) * i + size[0] / 30
            if i == 3:
                x_pos = (size[0] / 5) * i + size[0] / 15

            y_pos = (size[1] / 2.4) if i == 0 else (size[1] / 2) * -((0.5 * i) * -1) if i == 1 else (size[1] / 2) * -((0.1 * i) * -1) if i == 2 else (size[1] / 2) * -((0.1666666666666667 * i) * -1) if i == 3 else (size[1] / 2.25)
            position = (x_pos, y_pos)
            spawn_one_mondo(position, photo_scaled, i)

    if righteous.health == 0 and End_screen_time is None:
        End_screen_win_mondo(righteous,Fight)
        End_screen_time = time.time()

    while End_screen_time is not None:
        elapsed_time = time.time() - End_screen_time
        End_screen_win_mondo(righteous,Fight)

        if elapsed_time >= 3:
            Loading_Mondo_once = True
            End_screen_time = None
            righteous.position[0] = (size[0] / 2) - (righteous.Size_Righteous[0] / 2)
            righteous.bullets.clear()
            for mondo in mondos:
                mondo.bullets.clear()

    if len(mondos) == 0 and end_screen_start_time is None:
        End_screen_win_righteous(righteous,Fight)
        end_screen_start_time = time.time()

    while end_screen_start_time is not None:
        elapsed_time = time.time() - end_screen_start_time
        End_screen_win_righteous(righteous,Fight)

        if elapsed_time >= 5:
            Loading_Mondo_once = True
            Fight.Fight_With_mondo = False
            end_screen_start_time = None
            righteous.Coin_num_real += 50
            New_Coin_num(righteous)
            righteous.position[0] = (size[0] / 2) - (righteous.Size_Righteous[0] / 2)

    for mondo in mondos:
        mondo.Update(mouse_clicked,righteous)
        if mondo.health <= 0:
            mondos.remove(mondo)
        if len(mondos) == 1:
            mondo.mondo_disable = False

    righteous.righteous_move(Shop,righteous,Fight)