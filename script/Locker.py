import pygame
from Global_State import information_sharing, screen, size,size_of_Righteous

pygame.init()


locker_background = pygame.transform.scale(pygame.image.load("Photos\\locker\\backward_image.png"), (size[0],size[1]))
locker_one = pygame.transform.scale(pygame.image.load("Photos\\locker\\Clicking_pictures\\locker_one.png").convert_alpha(), (size[0],size[1]))

Righteous_boy_standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))

righteous_standing = pygame.transform.scale(
    pygame.image.load("Photos\\righteous\\righteous_Image_Style_2\\righteous_standing.png"),
    (int(size_of_Righteous[0]), int(size_of_Righteous[1]))
)

Rabbi_standing = pygame.transform.scale(
    pygame.image.load("Photos\\righteous\\Rabbi_Style_3\\Rabbi_standing.png"),
    (int(size_of_Righteous[0]), int(size_of_Righteous[1]))
)

#פלטפורמת הבחירה
background_select = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\background_select.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
First_part_select =  pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\buttons\\First_part_click.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_two_select = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\buttons\\Part_two_click.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_three_select = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\buttons\\Part_three_click.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))

First_part_select_Dark = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\Dark\\First_part_select_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_two_select_Dark = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\Dark\\Part_two_select_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_three_select_Dark = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\Dark\\Part_three_select_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))

dark_background = pygame.transform.scale(pygame.image.load("Photos\\locker\\dark_background.png").convert_alpha(), (size[0],size[1]))
Exit_select = pygame.transform.scale(pygame.image.load("Photos\\locker\\display_choosing\\buttons\\Exit_Buy.png").convert_alpha(), (size[0] / 30, size[1] / 25))

def is_mouse_over_image(image, image_pos, mouse_clicked):
    mouse_pos = pygame.mouse.get_pos()
    x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

    if 0 <= x < image.get_width() and 0 <= y < image.get_height():
        alpha = image.get_at((x, y)).a
        if mouse_clicked:
            return alpha != 0
    return False

def is_mouse_over_image_not_Transparent_background(image, image_pos, mouse_clicked):
        mouse_pos = pygame.mouse.get_pos()
        x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

        if 0 <= x < image.get_width() and 0 <= y < image.get_height():
            if mouse_clicked:
                return True
        return False

class Locker:
    def __init__(self):
        self.locker1 = []
        self.locker2 = []
        self.locker3 = []
        self.locker = []

        self.Size_background_select = background_select.get_size()
        self.Size_background_select = ((size[0] - self.Size_background_select[0]) / 2, 
                                    (size[1] - self.Size_background_select[1]) / 2 )
        
        self.Locker_open = False

        self.List_upgrades = [
            ["Righteous_boy", "righteous", "Rabbi"],
            ["Upgrade_speed", "life_upgrade", "gun"],
            ["Tallit", "prayer", "supervision_from_above"]
        ]
        
        self.List_Player_selection_options = ["prefer_first_skin","prefer_second_skin","prefer_third_skin"]
        self.Favorite_Skin = []

    def Reading_files(self):
        with open("data\\upgrades\\page_1\\all_the_upgrades.txt", "r") as upgrades:
            self.locker1 = upgrades.read().splitlines()

        with open("data\\upgrades\\page_2\\all_the_upgrades.txt", "r") as upgrades:
            self.locker2 = upgrades.read().splitlines()

        with open("data\\upgrades\\page_3\\all_the_upgrades.txt", "r") as upgrades:
            self.locker3 = upgrades.read().splitlines()

        self.locker = [self.locker1,self.locker2,self.locker3]

        with open("data\\Player_preferences\\Favorite_Skin.txt", "r") as Favorite_Skin:
            self.Favorite_Skin = Favorite_Skin.read().splitlines()

    def check_click(self,mouse_clicked):
        if is_mouse_over_image(locker_one,(0,0),mouse_clicked):
            self.Locker_open = True
            mouse_clicked = False
        elif is_mouse_over_image_not_Transparent_background(Exit_select,self.Size_background_select,mouse_clicked):
            self.Locker_open = False
        return mouse_clicked

    def locker_display(self,righteous,Fight,Shop):
        screen.blit(locker_one,(0,0))
        screen.blit(locker_background,(0,0))
        righteous.righteous_move(Shop,righteous,Fight)

        if self.Locker_open:
            righteous.can_move = False
            screen.blit(dark_background,(0,0))
            screen.blit(background_select,self.Size_background_select)
            screen.blit(Exit_select, self.Size_background_select)

            screen.blit(First_part_select,self.Size_background_select)
            screen.blit(Part_two_select,self.Size_background_select)
            screen.blit(Part_three_select,self.Size_background_select)

            if self.List_upgrades[0][0] in self.locker1: 
                screen.blit(Righteous_boy_standing, ((self.Size_background_select[0]) + size[0] / 60, self.Size_background_select[1] + (size[1] / 10.8)))
            else: 
                screen.blit(First_part_select_Dark, self.Size_background_select)

            if self.List_upgrades[0][2] in self.locker1:
                screen.blit(Rabbi_standing,  (self.Size_background_select[0] + (size[0] / 4.3), self.Size_background_select[1] + (size[1] / 10.8)))
            else: 
                screen.blit(Part_two_select_Dark, self.Size_background_select)

            if self.List_upgrades[0][1] in self.locker1:
                screen.blit(righteous_standing, (self.Size_background_select[0] + (size[0] / 2.18), self.Size_background_select[1] + (size[1] / 10.8)))
            else: 
                screen.blit(Part_three_select_Dark, self.Size_background_select)

            if self.List_Player_selection_options[0] in self.Favorite_Skin and self.List_upgrades[0][0] in self.locker1:
                screen.blit(Part_two_select_Dark, self.Size_background_select)
                screen.blit(Part_three_select_Dark, self.Size_background_select)
            elif self.List_Player_selection_options[1] in self.Favorite_Skin and self.List_upgrades[0][1] in self.locker1:
                screen.blit(First_part_select_Dark, self.Size_background_select)
                screen.blit(Part_two_select_Dark, self.Size_background_select)
            elif self.List_Player_selection_options[2] in self.Favorite_Skin and self.List_upgrades[0][2] in self.locker1:
                screen.blit(First_part_select_Dark, self.Size_background_select)
                screen.blit(Part_three_select_Dark, self.Size_background_select)

        else:
            righteous.can_move = True

    def Saving_preferences(self,mouse_clicked):
        if self.Locker_open:
            if is_mouse_over_image(First_part_select,self.Size_background_select,mouse_clicked):
                if len(self.locker1) >= 1:
                    if self.List_upgrades[0][0] == self.locker1[0]:
                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_first_skin"))

                        information_sharing.Updating_photos_main(0)

            elif is_mouse_over_image(Part_three_select,self.Size_background_select,mouse_clicked):
                if len(self.locker1) >= 2:
                    if self.List_upgrades[0][1] == self.locker1[1]:
                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_second_skin"))

                        information_sharing.Updating_photos_main(1)

            elif is_mouse_over_image(Part_two_select,self.Size_background_select,mouse_clicked):
                if len(self.locker1) >= 3:
                    if self.List_upgrades[0][2] == self.locker1[2]:
                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_third_skin"))

                        information_sharing.Updating_photos_main(2)

    def main(self,righteous,mouse_clicked,Fight,Shop):
        self.locker_display(righteous,Fight,Shop)
        mouse_clicked = self.check_click(mouse_clicked)
        self.Saving_preferences(mouse_clicked)
        self.Reading_files()
