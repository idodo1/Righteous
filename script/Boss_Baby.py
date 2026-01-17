import pygame
from Global_State import information_sharing, screen, size
from Battle_Area import *
import math

pygame.init()

clock = pygame.time.Clock()

baby_standing = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\baby_level_1\\standing_baby.png").convert_alpha(), (size[0] / 5, size[1] / 3.5))
baby_walks_right = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\baby_level_1\\baby_walks_right.png").convert_alpha(), (size[0] / 4.5, size[1] / 3))
baby_walking_left = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\baby_level_1\\baby_walking_left.png").convert_alpha(), (size[0] / 4.5, size[1] / 3))
standing_baby_level_2 = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\baby_level_2\\standing_baby.png").convert_alpha(), (size[0] / 5, size[1] / 3.5))

Player_won = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\player_winning_Bobby.png").convert_alpha(), (size[0], size[1]))
player_loses_baby = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\player_loses_baby.png").convert_alpha(), (size[0], size[1]))

Bamba_Nougat = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\Bamba_Nougat.png").convert_alpha(), (size[0] / 23, size[1] / 17.5))
normal_Bamba = pygame.transform.scale(pygame.image.load("Photos\\battles\\the_baby\\normal_Bamba.png").convert_alpha(), (size[0] / 23, size[1] / 17.5))

Fps_limit = 144
speed = Fps_limit / (Fps_limit / 10)
list_babies = []
create_once = False
avoid_step_up = False

def is_mouse_over_image(image, image_pos, mouse_clicked):
    mouse_pos = pygame.mouse.get_pos()
    x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

    if 0 <= x < image.get_width() and 0 <= y < image.get_height():
        alpha = image.get_at((x, y)).a
        if mouse_clicked:
            return alpha != 0
    return False

def create_baby():
    global create_once
    list_new_baby_boss = []
    for i in range(3):
        new_baby_boss = Baby(i)
        list_new_baby_boss.append(new_baby_boss)
    create_once = True
    return list_new_baby_boss

def New_Coin_num(righteous):
    with open("data\\coin_num.txt", "w") as Coin_num_file:
        Coin_num_file.write(str(int(righteous.Coin_num_real)))

class BabyBullet:
    def __init__(self, x, y, target):
        self.target = target

        if information_sharing.level_baby in [0,1]:
            self.image = normal_Bamba
        elif information_sharing.level_baby in [2,3]:
            self.image = Bamba_Nougat
        else: 
            self.image = normal_Bamba

        self.speed = 4
        self.angle = math.atan2(target[1] - y, target[0] - x)
        self.vx = self.speed * math.cos(self.angle)
        self.vy = self.speed * math.sin(self.angle)
        self.x = x
        self.y = y

    def move(self):
        self.x += self.vx
        self.y += self.vy

    def off_screen(self):
        return self.x < 0 or self.x > size[0] or self.y < 0 or self.y > size[1]

    def draw(self, screen):
        screen.blit(self.image, (int(self.x), int(self.y)))

    def check_collision(self, righteous):
        rx, ry = righteous.position
        rw, rh = righteous.Size_Righteous
        bullet_rect = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
        righteous_rect = pygame.Rect(rx, ry, rw, rh)

        if bullet_rect.colliderect(righteous_rect):
            for bullet_pixel_x in range(bullet_rect.width):
                for bullet_pixel_y in range(bullet_rect.height):
                    if bullet_rect.collidepoint(bullet_pixel_x + self.x, bullet_pixel_y + self.y):
                        alpha_bullet = self.image.get_at((bullet_pixel_x, bullet_pixel_y)).a
                        if alpha_bullet != 0:  
                            collision_x = int(self.x - rx) + bullet_pixel_x
                            collision_y = int(self.y - ry) + bullet_pixel_y
                            if 0 <= collision_x < righteous.Size_Righteous[0] and 0 <= collision_y < righteous.Size_Righteous[1]:
                                alpha_righteous = righteous.Image.get_at((collision_x, collision_y)).a
                                if alpha_righteous != 0:
                                    return True
        return False

class Baby:
    def __init__(self,num=0,image=baby_standing):
        self.image = image
        self.Size_baby = baby_standing.get_size()
        self.health = 10
        self.last_shot_time = time.time()
        self.bullets = []
        self.Run_Image_update = True

        positions = {
            0: [
                [(size[0] - self.Size_baby[0]) + size[0] / 25, 0],
                [(size[0] - self.Size_baby[0]) - size[0] / 10, (size[1] - self.Size_baby[1]) / 2],
                [(size[0] - self.Size_baby[0]) + size[0] / 25, (size[1] - self.Size_baby[1])]
            ],
            1: [
                [0, 0],
                [0 + size[0] / 10, (size[1] - self.Size_baby[1]) / 2],
                [0, (size[1] - self.Size_baby[1])]
            ],
            2: [
                [0, 0],
                [(size[0] - self.Size_baby[0]) / 2, (size[1] - (self.Size_baby[1] * 2)) / 2],
                [size[0] - self.Size_baby[0], 0]
            ],
            3: [
                [0, size[1] - self.Size_baby[1]],
                [(size[0] - self.Size_baby[0]) / 2, (size[1] - (self.Size_baby[1] / 30)) / 2],
                [size[0] - self.Size_baby[0], size[1] - self.Size_baby[1]]
                ]
            }

        self.position = positions[information_sharing.level_baby][num]

    def shoot(self, target,righteous):
        current_time = time.time()
        if current_time - self.last_shot_time >= 5:
            target_center_x = target[0] + righteous.Size_Righteous[0] / 2
            target_center_y = target[1] + righteous.Size_Righteous[1] / 2
            
            bullet = BabyBullet(self.position[0] + self.Size_baby[0] / 2, self.position[1] + self.Size_baby[1] / 2, (target_center_x, target_center_y))
            self.bullets.append(bullet)
            self.last_shot_time = current_time

    def update_bullets(self, righteous):
        for bullet in self.bullets:
            bullet.move()
            if bullet.off_screen():
                self.bullets.remove(bullet)
            elif bullet.check_collision(righteous):
                self.bullets.remove(bullet)
                righteous.health -= (information_sharing.level_baby + 1)
        
    def draw_bullets(self, screen):
        for bullet in self.bullets:
            bullet.draw(screen)

    def shooting(self, righteous):
        self.shoot(righteous.position,righteous)
        self.update_bullets(righteous)
        self.draw_bullets(screen)

    def check_collision(self, bullet):
        bx, by = self.position
        bw, bh = self.Size_baby

        bullet_x, bullet_y = bullet.position[0], bullet.position[1]
        bullet_width, bullet_height = bullet.bullet_size[0], bullet.bullet_size[1]

        if (
            bullet_x + bullet_width > bx and
            bullet_x < bx + bw and
            bullet_y + bullet_height > by and
            bullet_y < by + bh
        ):
            bullet_surface = bullet.shofar_bullet
            for bullet_pixel_x in range(bullet_width):
                for bullet_pixel_y in range(bullet_height):
                    alpha_bullet = bullet_surface.get_at((bullet_pixel_x, bullet_pixel_y)).a

                    if alpha_bullet != 0:
                        collision_x = int(bullet_x - bx) + bullet_pixel_x
                        collision_y = int(bullet_y - by) + bullet_pixel_y

                        if 0 <= collision_x < bw and 0 <= collision_y < bh:
                            alpha_baby = self.image.get_at((collision_x, collision_y)).a
                            if alpha_baby != 0:
                                return True
        return False

    def move(self, target, speed=0.25):
        global avoid_step_up
        
        if information_sharing.level_baby in [0,1]:
            dx = target.position[0] - self.position[0]
            step_x = speed if dx > 0 else -speed if dx < 0 else 0

            if abs(dx) <= speed:
                reset(righteous=target)
                avoid_step_up = True
                return
            self.position[0] += step_x
        
        elif information_sharing.level_baby in [2,3]:
            self.image = standing_baby_level_2
            speed = 0.1
            dy = target.position[1] - self.position[1]
            step_y = speed if dy > 0 else -speed if dy < 0 else 0
            
            if abs(dy) <= speed:
                reset(righteous=target)
                avoid_step_up = True
                return
            self.position[1] += step_y

    def draw(self,righteous):
        self.move(righteous)
        screen.blit(self.image,self.position)

    def Ball_testing(self,righteous):
        for bullet in righteous.bullets:
            if self.check_collision(bullet):
                righteous.bullets.remove(bullet)
                if self.health - 1 == 0:
                    list_babies.remove(self)
                    return
                self.health -= 1
                break

    def Image_update(self):
        if information_sharing.level_baby in [0,1]:
            pass
        elif information_sharing.level_baby in [2,3]:
            self.image = standing_baby_level_2
        self.Run_Image_update = False

    def main(self,righteous):
        if self.Run_Image_update:
            self.Image_update()
        self.draw(righteous)
        self.Ball_testing(righteous)
        self.shooting(righteous)           

def level_up(righteous,level_up_bool):
    if level_up_bool:
        information_sharing.level_baby += 1

    if information_sharing.level_baby == 0:
        righteous.position = [0, (size[1] - righteous.Size_Righteous[1] ) / 2 ]
    elif information_sharing.level_baby == 1:
        righteous.position = [(size[0] - righteous.Size_Righteous[0]) + size[0] / 25 , (size[1] - righteous.Size_Righteous[1]) / 2]
    elif information_sharing.level_baby == 2:
        righteous.position = [(size[0] - righteous.Size_Righteous[0]) / 2 , (size[1] - righteous.Size_Righteous[1])]
    elif information_sharing.level_baby == 3:
        righteous.position = [(size[0] - righteous.Size_Righteous[0]) / 2 , 0]

def check_collision(righteous):
    for baby in list_babies:
        righteous_x, righteous_y = righteous.position[0], righteous.position[1]
        righteous_width, righteous_height = righteous.Size_Righteous[0], righteous.Size_Righteous[1]

        baby_x, baby_y = baby.position[0], baby.position[1]
        baby_width, baby_height = baby.Size_baby[0], baby.Size_baby[1]

        if (righteous_x < baby_x + baby_width and
            righteous_x + righteous_width > baby_x and
            righteous_y < baby_y + baby_height and
            righteous_y + righteous_height > baby_y):
            return True

    return False

def reset(righteous):
    global create_once
    list_babies.clear()
    create_once = False
    righteous.health = 10
    level_up(righteous,False)

def winning_player(righteous, fight):
    global create_once
    righteous.Coin_num_real += 100
    New_Coin_num(righteous)
    information_sharing.level_baby = 0
    create_once = False
    fight.Fight_With_baby_boss = False
    information_sharing.Fight_With_baby_boss = False

    end_screen_start = time.time()
    while time.time() - end_screen_start < 5:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        screen.blit(righteous.Image, righteous.position)
        screen.blit(Player_won,(0,0))
        pygame.display.flip()
        
def winning_baby(righteous, fight):
    global create_once
    create_once = False
    list_babies.clear()
    righteous.health = 10
    level_up(righteous,False)

    end_screen_start = time.time()
    while time.time() - end_screen_start < 5:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        screen.blit(player_loses_baby,(0,0))
        pygame.display.flip()

def display_all_baby(righteous, shop, fight):
    global create_once, avoid_step_up
    
    screen.fill((0,0,0))
    for baby in list_babies:
        baby.main(righteous)
    righteous.righteous_move(shop,righteous,fight)

    if information_sharing.level_baby != 3 or righteous.health <= 0:
        if len(list_babies) == 0 and not(avoid_step_up):
            create_once = False
            level_up(righteous,True)
        if righteous.health <= 0:
            winning_baby(righteous, fight)
    
    elif len(list_babies) == 0:
        winning_player(righteous, fight)

    avoid_step_up = False

def main_baby_boss(righteous, shop, fight):
    global list_babies, create_once
    if not create_once:
        list_babies = create_baby()

    display_all_baby(righteous, shop, fight)

    if check_collision(righteous):
        reset(righteous)