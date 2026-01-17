import pygame
import random
from Global_State import screen_info,screen,size

pygame.init()

clock = pygame.time.Clock()

Size_Coin = [screen_info.current_w / 25 , screen_info.current_h /15]
Coin_Items = []

coin_Image = pygame.transform.scale(pygame.image.load("Photos\\coin.png"), (Size_Coin[0], Size_Coin[1]))

Fps_limit = 144

class Coin:
    def __init__(self,Pos_x,Pos_Y, Image):
        self.Image = Image
        self.Image = coin_Image
        self.Position = [Pos_x, Pos_Y]

    def move(self):
        self.Position[1] += Fps_limit / (Fps_limit / 3)
        screen.blit(self.Image, self.Position)

    def check_collision(righteous, Coin_Items):
        for coin in Coin_Items:
            righteous_rect = pygame.Rect(righteous.position[0], righteous.position[1], righteous.Size_Righteous[0], righteous.Size_Righteous[1])
            coin_rect = pygame.Rect(coin.Position[0], coin.Position[1], Size_Coin[0], Size_Coin[1])

            if righteous_rect.colliderect(coin_rect):
                Coin_Items.remove(coin)
                righteous.Coin_num_real += 1
                righteous.New_Coin_num("update",righteous.Coin_num_real)

    def Coin_spawn(righteous):
        Position_Coin = [0,0]
        for i in range(3):
            if len(Coin_Items) < 3:
                Position_Coin[1] = random.randrange(-100, -50)
                Position_Coin[0] = random.randint(0, int(size[0]) - int(Size_Coin[0]))
                Coin_Item = Coin(Position_Coin[0], Position_Coin[1], coin_Image)
                Coin_Items.append(Coin_Item)
        for coin in Coin_Items:
            coin.move()
            Coin.check_collision(righteous,Coin_Items)

            if coin.Position[1] >= size[1]:
                Coin_Items.remove(coin)
            else: 
                screen.blit(coin.Image, coin.Position)
                