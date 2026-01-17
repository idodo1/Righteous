import pygame
from Global_State import information_sharing, screen, size, screen_info,size_of_Righteous
from Battle_Area import *

shofar_bullet = pygame.transform.scale(pygame.image.load("Photos\\battles\\bullets\\shofar.png").convert_alpha(), (size[0] / 30, size[1] / 20))

class Righteous:
    def __init__(self,settings):
        self.Coin_num_real = 0
        self.Gravity = 0
        self.last_shot_time = 0
        self.health = 10
        self.Image_standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
        self.Righteous_Image_Left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_left.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
        self.Righteous_Image_Right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_right.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1] )))
        self.Image = self.Image_standing
        self.Size_Righteous = self.Image_standing.get_size()
        self.position = [(size[0] / 2) - (self.Size_Righteous[0] / 2), size[1] - self.Size_Righteous[1]]
        self.on_floor = False
        self.Shop = False
        self.Battle_complex = False
        self.open_closet = False
        self.can_move = True
        self.draw_righteous = True
        self.settings_open = False
        self.size_of_Righteous = [screen_info.current_w / 8, screen_info.current_h / 3]
        self.bullets = []
        self.font = pygame.font.SysFont(None, 48)
        self.settings = settings
        
    def New_Coin_num(self, status, Coin_num):
        if status == "read":
            Coin_num_file = open("data\\coin_num.txt", "r")
            self.Coin_num_real = Coin_num_file.read()
            self.Coin_num_real = int(self.Coin_num_real)
            Coin_num_file.close()
            return self.Coin_num_real
        elif status == "update":
            Coin_num_file = open("data\\coin_num.txt", "w")
            Coin_num_file.write(str(int(Coin_num)))
            Coin_num_file.close()

    def move(self, Shop, righteous, Fight):
        keys = pygame.key.get_pressed()
        
        key_left = self.settings.get_key('left') or pygame.K_a
        key_right = self.settings.get_key('right') or pygame.K_d
        key_jump = self.settings.get_key('jump') or pygame.K_SPACE
        key_up = self.settings.get_key('up') or pygame.K_w
        key_down = self.settings.get_key('down') or pygame.K_s

        speed = information_sharing.Fps_limit / (information_sharing.Fps_limit / 10)
        speed_upgrade = information_sharing.Fps_limit / (information_sharing.Fps_limit / 23)

        if information_sharing.Fight_With_baby_boss:
            self.Gravity = 0
        elif not self.Shop and not self.Battle_complex:
            self.position[1] += self.Gravity

        if (information_sharing.Fight_With_baby_boss and information_sharing.level_baby not in [0,1]) or not information_sharing.Fight_With_baby_boss:
            if keys[key_left]:
                can_move = False

                if self.open_closet:
                    can_move = self.position[0] >= 0
                elif Shop.inside_store:
                    can_move = self.position[0] - (self.Size_Righteous[0] / 100) > 0
                else:
                    can_move = True

                if can_move:
                    self.position[0] -= speed
                    self.Image = self.Righteous_Image_Right
                else:
                    self.Image = self.Image_standing

            if keys[key_right]:
                can_move = False

                if not righteous.Battle_complex:
                    can_move = True
                elif righteous.Battle_complex and self.position[0] + self.Size_Righteous[0] * 1.7 <= size[0]:
                    can_move = True

                if can_move:
                    self.position[0] += speed
                    self.Image = self.Righteous_Image_Left

        if keys[key_jump] and self.on_floor and not information_sharing.Fight_With_baby_boss and not Fight.Fight_With_mondo:
            self.Gravity = -10
            self.position[1] += self.Gravity

        if keys[key_up] or keys[key_down]:
            can_move = False

            if information_sharing.Fight_With_baby_boss:
                if not information_sharing.level_baby in [2, 3]:
                    if keys[key_up] and self.position[1] > 0:
                        can_move = True
                    elif keys[key_down] and self.position[1] + self.Size_Righteous[1] < size[1]:
                        can_move = True

            else:
                if self.Shop or Shop.inside_store or self.Battle_complex or Fight.Fight_With_mondo or information_sharing.Fight_With_baby_boss:
                    if keys[key_up] and not Fight.Fight_With_mondo:
                        if not Shop.inside_store and not self.Shop and self.position[1] > size[1] / 3.5:
                            can_move = True
                        elif Shop.inside_store and self.position[1] > size[1] / 2 or not Shop.inside_store and self.Shop and self.position[1] > size[1] / 1.8:
                            can_move = True
                    elif keys[key_down] and self.position[1] + self.Size_Righteous[1] < size[1]:
                        can_move = True

            if can_move:
                if keys[key_up]:
                    self.position[1] -= speed
                elif keys[key_down]:
                    self.position[1] += speed

        if not information_sharing.Fight_With_baby_boss:
            if self.position[1] + self.Size_Righteous[1] >= size[1]:
                self.Gravity = 0
                self.on_floor = True
            else:
                self.Gravity += 0.2
                self.on_floor = False

        if not any(keys):
            self.Image = self.Image_standing


    def area_check(self,Fight):
        if information_sharing.Fight_With_baby_boss:
            if self.position[0] < 0 - self.Size_Righteous[0]:
                self.position[0] = size[0]
            elif self.position[0] > size[0]:
                self.position[0] = 0

            if self.position[1] < 0:
                self.position[1] = 0
            elif self.position[1] + self.Size_Righteous[1] > size[1]:
                self.position[1] = size[1] - self.Size_Righteous[1] 

            self.Shop = False
            self.Battle_complex = False
            self.open_closet = False
            return

        if self.position[0] <= 0 - self.Size_Righteous[0] and not self.Shop:
            self.position[0] = size[0]
            self.Shop = True

        elif self.position[0] >= size[0] and self.Shop:
            self.position[0] = 0
            self.Shop = False

        if self.position[0] <= 0 - self.Size_Righteous[0] and self.Shop and not self.open_closet:
            self.Shop = False
            self.open_closet = True
            self.position[0] = size[0] - self.Size_Righteous[0]

        elif self.position[0] >= size[0] and not self.Shop and self.open_closet:
            self.open_closet = False
            self.Shop = True
            self.position[0] = 0

        if self.position[0] >= size[0] and not self.Battle_complex and not self.Shop:
            self.position[0] = 0 + self.Size_Righteous[0]
            self.Battle_complex = True

        elif self.position[0] <= 0 and self.Battle_complex and not self.Shop:
            self.position[0] = size[0]
            self.Battle_complex = False

        if Fight.Fight_With_mondo or information_sharing.Fight_With_baby_boss:
            self.Shop = False
            self.Battle_complex = False

    def righteous_move(self,Shop,righteous,Fight):
        if self.draw_righteous:
            screen.blit(self.Image, self.position)
        if self.can_move:
            self.move(Shop,righteous,Fight)

        self.area_check(Fight)
        self.New_Coin_num("read", 0)
        
    def Inventory_Draw(self,color):
        coin_text = self.font.render(f'{self.Coin_num_real}', True, color)
        screen.blit(coin_text, (50, 50))

    def shoot(self, mouse_pos,mouse_clicked_one):
        current_time = pygame.time.get_ticks()
        if mouse_clicked_one and current_time - self.last_shot_time > 400:

            bullet = Bullet(self.position[0] + self.Size_Righteous[0] / 2, self.position[1] + self.Size_Righteous[1] / 2, mouse_pos)
            self.bullets.append(bullet)
            self.last_shot_time = current_time

    def update_bullets(self, mondos):
        for bullet in self.bullets:
            bullet.move()
            if bullet.off_screen():
                self.bullets.remove(bullet)
            else:
                for bullet in self.bullets:
                    for mondo in mondos:
                        if not mondo.mondo_disable:
                            if bullet.check_collision(mondo):
                                self.bullets.remove(bullet)
                                mondo.health -= 1
                                break

    def draw_bullets(self, screen):
        for bullet in self.bullets:
            bullet.draw(screen)

    def main_shot(self,mouse_clicked_one,mouse_pos):
        self.shoot(mouse_pos,mouse_clicked_one)
        self.update_bullets(mondos)
        self.draw_bullets(screen)

class Bullet:
    def __init__(self, x, y, target):
        self.position = [x, y]
        self.speed = 10
        self.target = target
        self.shofar_bullet = shofar_bullet
        self.bullet_size = self.shofar_bullet.get_size()
        self.calculate_direction()

    def calculate_direction(self):
        direction_x = self.target[0] - self.position[0]
        direction_y = self.target[1] - self.position[1]
        distance = math.sqrt(direction_x**2 + direction_y**2)
        self.direction = [direction_x / distance, direction_y / distance]

    def move(self):
        self.position[0] += self.direction[0] * self.speed
        self.position[1] += self.direction[1] * self.speed

    def off_screen(self):
        return self.position[1] < 0 or self.position[1] > size[1] or self.position[0] < 0 or self.position[0] > size[0]

    def draw(self, screen):
        screen.blit(self.shofar_bullet, (int(self.position[0]), int(self.position[1])))
    
    def check_collision(self, mondo):
        mx, my = mondo.position
        mw, mh = mondo.Size_Mondo

        if mx < self.position[0] < mx + mw and my < self.position[1] < my + mh:
            bullet_width, bullet_height = self.bullet_size

            for bullet_pixel_x in range(bullet_width):
                for bullet_pixel_y in range(bullet_height):
                    alpha_bullet = self.shofar_bullet.get_at((bullet_pixel_x, bullet_pixel_y)).a

                    if alpha_bullet != 0:
                        collision_x = int(self.position[0] - mx) + bullet_pixel_x
                        collision_y = int(self.position[1] - my) + bullet_pixel_y

                        if 0 <= collision_x < mondo.image.get_width() and 0 <= collision_y < mondo.image.get_height():
                            alpha_mondo = mondo.image.get_at((collision_x, collision_y)).a
                            if alpha_mondo != 0:
                                return True
        return False