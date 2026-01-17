import pygame

pygame.init()

screen_info = pygame.display.Info()
size = [screen_info.current_w , screen_info.current_h]
screen = pygame.display.set_mode(size)

size_of_Righteous = [screen_info.current_w / 5, screen_info.current_h / 3]

Righteous_standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
Righteous_Image_Left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_left.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
Righteous_Image_Right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_right.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1] )))

class Global_State:
    def __init__(self):
        self.Update_pictures = True
        self.standing = None
        self.walking_left = None
        self.walking_right = None
        self.standing = Righteous_standing
        self.walking_left = Righteous_Image_Left
        self.walking_right = Righteous_Image_Right
        self.game_loaded = False
        self.level_baby = 0
        self.Fight_With_baby_boss = False
        self.Fps_limit = 144

    def Update_photos(self,standing,walking_left,walking_right):
        self.standing = standing
        self.walking_left = walking_left
        self.walking_right = walking_right

    def Updating_photos(self,num):
        with open("data\\Player_preferences\\Favorite_Skin.txt", "r") as file:
            self.Favorite_Skin = file.read().strip()

        self.Update_pictures = True

        if num == 0 or "prefer_first_skin" in self.Favorite_Skin:
            self.standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_left.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_right.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            
        elif num == 1 or "prefer_second_skin" in self.Favorite_Skin:
            self.standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_Image_Style_2\\righteous_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_Image_Style_2\\righteous_walking_left.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_Image_Style_2\\righteous_walking_right.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1] )))

        elif num == 2 or "prefer_third_skin" in self.Favorite_Skin:
            self.standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\Rabbi_Style_3\\Rabbi_standing.png"), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\Rabbi_Style_3\\Rabbi_walking_left.png"), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
            self.walking_right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\Rabbi_Style_3\\Rabbi_walking_right.png"), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))

    def Updating_photos_main(self,num):
        self.Updating_photos(num)

information_sharing = Global_State()