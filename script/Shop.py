import pygame
from Global_State import information_sharing, screen, size,size_of_Righteous

pygame.init()

clock = pygame.time.Clock()

shop_background = pygame.transform.scale(pygame.image.load("Photos\\Shop\\shop_bacraond.png"), (size[0],size[1]))
Store_Inside = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Store_Inside.png"), (size[0],size[1]))
Store_Inside_counter = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Store_Inside_removebg.png").convert_alpha(), (size[0],size[1]))

Image_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Tip\\tip.png").convert_alpha(), (size[0],size[1]))
Image_Home_screen_Give_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Tip\\give_tip.png").convert_alpha(), (size[0],size[1]))
Image_minus_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Tip\\minus.png").convert_alpha(), (size[0],size[1]))
Image_plus_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Tip\\plus.png").convert_alpha(), (size[0],size[1]))
Black_right_arrow_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Tip\\Black_right_arrow.png").convert_alpha(), (size[0] / 40, size[1] / 30))

Image_Door = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\the_door.png").convert_alpha(), (size[0] / 2, size[1]))
Image_Shop = pygame.transform.scale(pygame.image.load("Photos\\Shop\\shop.png").convert_alpha(), (size[0], size[1]))
Store_Inside_pressing = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\Store_Inside_pressing.png").convert_alpha(), (size[0],size[1]))

#הקנייה מהחנות - תמונות
store_background_buying = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\store_background_buying.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
First_part_shop_buy_Not_Dark =  pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Not_Dark\\First_part_shop_buy.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_two_shop_buy_Not_Dark = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Not_Dark\\Part_two_shop_buy.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_three_shop_buy_Not_Dark = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Not_Dark\\Part_three_shop_buy.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))

First_part_shop_buy_Dark = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Dark\\First_part_shop_buy_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_two_shop_buy_Dark = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Dark\\Part_two_shop_buy_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))
Part_three_shop_buy_Dark = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Dark\\Part_three_shop_buy_Dark.png").convert_alpha(), (size[0] / 1.5, size[1] / 2))

Exit_Buy = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Exit_Buy.png").convert_alpha(), (size[0] / 30, size[1] / 25))
Exit_Buy_Tip = pygame.transform.scale(pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\Exit_Buy.png").convert_alpha(), (size[0] / 40, size[1] / 30))

Righteous_boy_standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))

righteous_standing = pygame.transform.scale(
    pygame.image.load("Photos\\righteous\\righteous_Image_Style_2\\righteous_standing.png"),
    (int(size_of_Righteous[0]), int(size_of_Righteous[1]))
)

Rabbi_standing = pygame.transform.scale(
    pygame.image.load("Photos\\righteous\\Rabbi_Style_3\\Rabbi_standing.png"),
    (int(size_of_Righteous[0]), int(size_of_Righteous[1]))
)

#שדרוג אמצע
Tallit_Image = pygame.image.load("Photos\\Shop\\Buy\\Tallit.png")
Size_Tallit = Tallit_Image.get_size()
Tallit_Image = pygame.transform.scale(
    pygame.image.load("Photos\\Shop\\Buy\\Tallit.png"),
    (int(size[0] /2.6 ), int(size[1] /1.67 ))
)

prayer_Image = pygame.image.load("Photos\\Shop\\Buy\\prayer.png")
Size_prayer = prayer_Image.get_size()
prayer_Image = pygame.transform.scale(
    pygame.image.load("Photos\\Shop\\Buy\\prayer.png"),
    (int(size[0] /3.2 ), int(size[0] /4))
)

Supervision_from_above_Image = pygame.transform.scale(
    pygame.image.load("Photos\\Shop\\Buy\\supervision_from_above.png"),
    (int(size[0] /5 ), int(size[0] /5))
)

store_background_buying = pygame.transform.scale(
    pygame.image.load("Photos\\Shop\\Inside_Shop\\buying\\store_background_buying.png").convert_alpha(),
    (size[0] / 1.5, size[1] / 2)
)
dark_background = pygame.transform.scale(pygame.image.load("Photos\\locker\\dark_background.png").convert_alpha(), (size[0],size[1]))

teleport_player = False
font_size = size[1] / 24

font = pygame.font.Font("data\\Font\\PressStart2P-Regular.ttf", int(font_size))

def display_text(text, font , color, position):
    lines = text.split('\n')
    for i, line in enumerate(lines):
        text_surface = font.render(line, True, color)
        screen.blit(text_surface, (position[0], position[1] + i * font.get_height()))

class Shop:
    def __init__(self):
        self.position = [0, 0]
        self.Image_Shop = Image_Shop
        self.Size_Shop = Image_Shop.get_size()

        self.page_num = 1
        self.Coin_num_real = 0
        self.Tip_Num = 0

        self.Image_Door = Image_Door
        self.Size_Door = Image_Door.get_size()
        self.stop_teleport = False

        self.Size_store_background_buying = store_background_buying.get_size()
        self.Size_Of_Buying_Shop = ((size[0] - self.Size_store_background_buying[0]) / 2, 
                                    (size[1] - self.Size_store_background_buying[1]) / 2 )

        self.inside_store = False
        self.draw_buying = False
        self.give_tip = False

        self.Page_One_full = False
        self.Page_two_full = False
        self.Page_three_full = False

        self.all_the_upgrades_page_1_list = []
        self.all_the_upgrades_page_2_list = []
        self.all_the_upgrades_page_3_list = []
        
        self.List_upgrades = [
            ["Righteous_boy", "righteous", "Rabbi"],
            ["Upgrade_speed", "life_upgrade", "gun"],
            ["Tallit", "prayer", "supervision_from_above"]
        ]

    def Page_num(self):
        with open("data\\upgrades\\page_1\\all_the_upgrades.txt", "r") as f:
            self.all_the_upgrades_page_1_list = f.read().splitlines()

        with open("data\\upgrades\\page_2\\all_the_upgrades.txt", "r") as f:
            self.all_the_upgrades_page_2_list = f.read().splitlines()

        with open("data\\upgrades\\page_3\\all_the_upgrades.txt", "r") as f:
            self.all_the_upgrades_page_3_list = f.read().splitlines()
        
        if len(self.all_the_upgrades_page_1_list) == 3:
            self.Page_One_full = True
        if len(self.all_the_upgrades_page_2_list) == 3:
            self.Page_two_full = True
        if len(self.all_the_upgrades_page_3_list) == 3:
            self.Page_three_full = True

        self.Page_Number()

    def Page_Number(self):
        if self.Page_One_full:
            self.page_num = 2
        if self.Page_two_full:
            self.page_num = 3

    def New_Coin_num(self):
        with open("data\\coin_num.txt", "r") as Coin_num_file:
            self.Coin_num_real = Coin_num_file.read()
        return self.Coin_num_real
    
    def check_click_on_images(self, mouse_clicked):
        if self.is_mouse_over_image(First_part_shop_buy_Not_Dark, self.Size_Of_Buying_Shop, mouse_clicked):
            return "Clicked_on_First_part_shop_buy"
        elif self.is_mouse_over_image(Part_two_shop_buy_Not_Dark, self.Size_Of_Buying_Shop, mouse_clicked):
            return "Clicked_on_Part_two_shop_buy"
        elif self.is_mouse_over_image(Part_three_shop_buy_Not_Dark, self.Size_Of_Buying_Shop, mouse_clicked):
            return "Clicked_on_Part_three_shop_buy"
        
    def Buying(self, mouse_clicked,righteous):
        righteous.can_move = False
        
        result = self.check_click_on_images(mouse_clicked)

        if self.page_num == 1:
            if result == "Clicked_on_First_part_shop_buy":
                if int(self.Coin_num_real) >= 10 and self.List_upgrades[0][0] not in self.all_the_upgrades_page_1_list:
                        self.Coin_num_real = int(self.Coin_num_real) - 10
                        self.all_the_upgrades_page_1_list.append(self.List_upgrades[0][0])
                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_first_skin"))

                        information_sharing.Updating_photos(0)

                elif int(self.Coin_num_real) >= 20 and self.List_upgrades[0][1] not in self.all_the_upgrades_page_1_list and self.List_upgrades[0][0] in self.all_the_upgrades_page_1_list:
                        self.Coin_num_real = int(self.Coin_num_real) - 20
                        self.all_the_upgrades_page_1_list.append(self.List_upgrades[0][1])
                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_second_skin"))

                        information_sharing.Updating_photos(1)

                elif int(self.Coin_num_real) >= 30 and self.List_upgrades[0][2] not in self.all_the_upgrades_page_1_list and self.List_upgrades[0][1] in self.all_the_upgrades_page_1_list:
                        self.Coin_num_real = int(self.Coin_num_real) - 30
                        self.all_the_upgrades_page_1_list.append(self.List_upgrades[0][2])

                        with open("data\\Player_preferences\\Favorite_Skin.txt", "w") as Favorite_Skin:
                            Favorite_Skin.write(str("prefer_third_skin"))
                            
                        information_sharing.Updating_photos(2)

                with open("data\\upgrades\\page_1\\all_the_upgrades.txt", "w") as w:
                    for item in self.all_the_upgrades_page_1_list:
                        w.write(item + "\n")
                with open("data\\coin_num.txt", "w") as Coin_num_file:
                    Coin_num_file.write(str(int(self.Coin_num_real)))

        elif self.page_num == 2:
            if result == "Clicked_on_Part_three_shop_buy":
                if int(self.Coin_num_real) >= 40 and self.List_upgrades[1][0] not in self.all_the_upgrades_page_2_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 40
                    self.all_the_upgrades_page_2_list.append(str(self.List_upgrades[1][0]))

                elif int(self.Coin_num_real) >= 50 and self.List_upgrades[1][1] not in self.all_the_upgrades_page_2_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 50
                    self.all_the_upgrades_page_2_list.append(self.List_upgrades[1][1])

                elif int(self.Coin_num_real) >= 60 and self.List_upgrades[1][2] not in self.all_the_upgrades_page_2_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 60
                    self.all_the_upgrades_page_2_list.append(self.List_upgrades[1][2])

                with open("data\\upgrades\\page_2\\all_the_upgrades.txt", "w") as w:
                    for item in self.all_the_upgrades_page_2_list:
                        w.write(item + "\n")
                with open("data\\coin_num.txt", "w") as Coin_num_file:
                    Coin_num_file.write(str(int(self.Coin_num_real)))

        elif self.page_num == 3:
            if result == "Clicked_on_Part_two_shop_buy":
                if int(self.Coin_num_real) >= 70 and self.List_upgrades[2][0] not in self.all_the_upgrades_page_3_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 70
                    self.all_the_upgrades_page_3_list.append(str(self.List_upgrades[2][0]))

                elif int(self.Coin_num_real) >= 80 and self.List_upgrades[2][1] not in self.all_the_upgrades_page_3_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 80
                    self.all_the_upgrades_page_3_list.append(self.List_upgrades[2][1])

                elif int(self.Coin_num_real) >= 90 and self.List_upgrades[2][2] not in self.all_the_upgrades_page_3_list:
                    self.Coin_num_real = int(self.Coin_num_real) - 90
                    self.all_the_upgrades_page_3_list.append(self.List_upgrades[2][2])

                with open("data\\upgrades\\page_3\\all_the_upgrades.txt", "w") as w:
                    for item in self.all_the_upgrades_page_3_list:
                        w.write(item + "\n")
                with open("data\\coin_num.txt", "w") as Coin_num_file:
                    Coin_num_file.write(str(int(self.Coin_num_real)))

    def store_display(self,righteous,mouse_clicked,Fight):
        screen.fill((0,0,0))
        if self.inside_store:
            screen.blit(Image_Tip,(0, 0))
            screen.blit(Store_Inside_pressing, (0, 0))
            screen.blit(Store_Inside, (0, 0)) 
            righteous.Inventory_Draw((255,255,255))
            righteous.righteous_move(self,righteous,Fight)

            if ((righteous.position[1] - righteous.Size_Righteous[1]) <= (size[1] / 4)):
                screen.blit(Store_Inside_counter,(0,0))

            if self.is_mouse_over_image(Store_Inside_pressing,(0,0),mouse_clicked) and not self.draw_buying and not self.give_tip:
                self.draw_buying = True
            elif self.is_mouse_over_image_not_Transparent_background(Exit_Buy, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]), mouse_clicked) and self.draw_buying and not self.give_tip:
                self.draw_buying = False
        
            if self.is_mouse_over_image(Image_Tip,(0,0),mouse_clicked) and not self.give_tip and not self.draw_buying:
                self.give_tip = True
            elif self.is_mouse_over_image_not_Transparent_background(Exit_Buy_Tip ,(size[0] / 2.6, size[1] / 15),mouse_clicked) and self.give_tip and not self.draw_buying:
                self.give_tip = False
                self.Tip_Num = 0
                
            screen.blit(self.Image_Door,(size[0] - self.Size_Door[0], 0))

            if self.draw_buying:
                screen.blit(dark_background,(0,0))
                screen.blit(store_background_buying, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                screen.blit(First_part_shop_buy_Not_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                screen.blit(Part_two_shop_buy_Not_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                screen.blit(Part_three_shop_buy_Not_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                screen.blit(Exit_Buy, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                if not self.Page_One_full:
                    screen.blit(Part_three_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                    screen.blit(Part_two_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                    if self.List_upgrades[0][0] not in self.all_the_upgrades_page_1_list:
                        screen.blit(Righteous_boy_standing, ((self.Size_Of_Buying_Shop[0]) + size[0] / 60, self.Size_Of_Buying_Shop[1] + (size[1] / 10.8)))
                    elif self.List_upgrades[0][1] not in self.all_the_upgrades_page_1_list:
                        screen.blit(righteous_standing, ((self.Size_Of_Buying_Shop[0]) + size[0] / 60, self.Size_Of_Buying_Shop[1] + (size[1] / 10.8)))
                    elif self.List_upgrades[0][2] not in self.all_the_upgrades_page_1_list:
                        screen.blit(Rabbi_standing, (self.Size_Of_Buying_Shop[0] + (size[0] / 55), self.Size_Of_Buying_Shop[1] + (size[0] / 19.2)))

                elif not self.Page_two_full:
                    screen.blit(First_part_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                    screen.blit(Part_two_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                    if self.List_upgrades[1][0] not in self.all_the_upgrades_page_2_list:
                        display_text("Upgrade\n speed", font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + size[0] / 2.08, self.Size_Of_Buying_Shop[1] + size[1] / 5.5))
                    elif self.List_upgrades[1][1] not in self.all_the_upgrades_page_2_list:
                        display_text(" life\nupgrade", font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + size[0] / 2.1, self.Size_Of_Buying_Shop[1] + size[1] / 5.5))
                    elif self.List_upgrades[1][2] not in self.all_the_upgrades_page_2_list:
                        display_text("  Gun", font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + size[0] / 2.1, self.Size_Of_Buying_Shop[1] + size[1] / 5))

                elif not self.Page_three_full:
                    screen.blit(First_part_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                    screen.blit(Part_three_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                    if self.List_upgrades[2][0] not in self.all_the_upgrades_page_3_list:
                        screen.blit(Tallit_Image, (self.Size_Of_Buying_Shop[0] + size[0] / 7.1, self.Size_Of_Buying_Shop[1] + size[1] / -7.2))
                    elif self.List_upgrades[2][1] not in self.all_the_upgrades_page_3_list:
                        screen.blit(prayer_Image, (self.Size_Of_Buying_Shop[0] + size[0] / 4.62, self.Size_Of_Buying_Shop[1] + size[1] /60))
                    elif self.List_upgrades[2][2] not in self.all_the_upgrades_page_3_list:
                        screen.blit(Supervision_from_above_Image, (self.Size_Of_Buying_Shop[0] + size[0] / 4.26 , self.Size_Of_Buying_Shop[1] + size[1] / 12.7))
                else:
                    screen.blit(First_part_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                    screen.blit(Part_two_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))
                    screen.blit(Part_three_shop_buy_Dark, (self.Size_Of_Buying_Shop[0], self.Size_Of_Buying_Shop[1]))

                self.Price_display()

            elif self.give_tip:
                righteous.can_move = False

                screen.blit(Image_minus_Tip,(0,0))
                screen.blit(Image_plus_Tip,(0,0))
                screen.blit(Image_Home_screen_Give_Tip,(0,0))    
                screen.blit(Exit_Buy_Tip,(size[0] / 2.6 ,size[1] / 15))
                screen.blit(Black_right_arrow_Tip, (size[0] / 1.7 ,size[1] / 15))
                new_font_size = size[1] / 50
                new_font = pygame.font.Font("data\\Font\\PressStart2P-Regular.ttf", int(new_font_size))

                display_text("Tip the seller", new_font, (0,0,0), (size[0] / 2.37, size[1] / 14))

                if self.is_mouse_over_image(Image_plus_Tip,(0,0),mouse_clicked):
                    if self.Tip_Num < 100:
                        if int(self.Coin_num_real) > int(self.Tip_Num):
                            self.Tip_Num += 1
                elif self.is_mouse_over_image(Image_minus_Tip,(0,0),mouse_clicked):
                    if self.Tip_Num >= 1:
                        self.Tip_Num -= 1

                if self.is_mouse_over_image_not_Transparent_background(Black_right_arrow_Tip ,(size[0] / 1.7 ,size[1] / 15),mouse_clicked) and self.Tip_Num > 0:
                    self.Coin_num_real = int(self.Coin_num_real) - int(self.Tip_Num)
                    self.Tip_Num = 0
                    self.give_tip = False

                    with open("data\\coin_num.txt", "w") as Coin_num_file:
                        Coin_num_file.write(str(int(self.Coin_num_real)))

                display_text(str(self.Tip_Num), font, (0,0,0), (self.Size_Of_Buying_Shop[0] + size[0] / 3.15, self.Size_Of_Buying_Shop[1] + size[1] / 4.5))

            else:
                righteous.can_move = True


        else:
            screen.blit(shop_background, (0, 0))
            screen.blit(self.Image_Shop, (0, 0))
            righteous.Inventory_Draw((0,0,0))
            righteous.righteous_move(self,righteous,Fight)

    def Price_display(self):
        New_font_size = size[1] / 30
        New_font = pygame.font.Font("data\\Font\\PressStart2P-Regular.ttf", int(New_font_size))

        if self.page_num == 1:
            if self.Check_mouse_over_image(First_part_shop_buy_Not_Dark,self.Size_Of_Buying_Shop):
                if len(self.all_the_upgrades_page_1_list) == 0:
                    display_text("10", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 11), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_1_list) == 1:
                    display_text("20", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 11), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_1_list) == 2:
                    display_text("30", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 11), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
        elif self.page_num == 2:
            if self.Check_mouse_over_image(Part_three_shop_buy_Not_Dark,self.Size_Of_Buying_Shop):
                if len(self.all_the_upgrades_page_2_list) == 0:
                    display_text("40", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 1.85), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_2_list) == 1:
                    display_text("50", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 1.85), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_2_list) == 2:
                    display_text("60", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 1.85), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
        elif self.page_num == 3:
            if self.Check_mouse_over_image(Part_two_shop_buy_Not_Dark,self.Size_Of_Buying_Shop):
                if len(self.all_the_upgrades_page_3_list) == 0:
                    display_text("70", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 3.2), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_3_list) == 1:
                    display_text("80", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 3.2), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))
                elif len(self.all_the_upgrades_page_3_list) == 2:
                    display_text("90", New_font, (0, 0, 0), (self.Size_Of_Buying_Shop[0] + (size[0] / 3.2), self.Size_Of_Buying_Shop[1] + (size[0] / 230)))

    def check_collision(self, righteous, mouse_clicked):
        shop_rect = pygame.Rect(self.position[0], self.position[1], self.Size_Shop[0], self.Size_Shop[1])
        door_rect = pygame.Rect(size[0] - self.Size_Door[0], 0, self.Size_Door[0], self.Size_Door[1])
        righteous_rect = pygame.Rect(righteous.position[0], righteous.position[1], righteous.Size_Righteous[0], righteous.Size_Righteous[1])

        if self.check_collision_area(self.Image_Shop, righteous_rect, shop_rect, self.inside_store, self.is_mouse_over_image(self.Image_Shop,(0,0),mouse_clicked), is_shop=True):
            mouse_clicked = False
            self.inside_store = True

        elif self.check_collision_area(self.Image_Door, righteous_rect, door_rect, self.inside_store, mouse_clicked, is_shop=False):
            self.inside_store = False
            self.stop_teleport = False
            righteous.position[0] = size[0] - righteous.Size_Righteous[0]
            righteous.position[1] = size[1] - righteous.Size_Righteous[1]
        return mouse_clicked
    
    def check_collision_area(self, image, righteous_rect, area_rect, inside_store, mouse_clicked, is_shop):
        if righteous_rect.colliderect(area_rect):
            relative_x, relative_y = righteous_rect.centerx - area_rect.x, righteous_rect.centery - area_rect.y
            if 0 <= relative_x < image.get_width() and 0 <= relative_y < image.get_height():
                alpha = image.get_at((int(relative_x), int(relative_y))).a
                if is_shop:
                    return not inside_store and mouse_clicked and alpha != 0
                else:
                    return inside_store and alpha != 0
        return False

    
    def is_mouse_over_image(self, image, image_pos, mouse_clicked):
        mouse_pos = pygame.mouse.get_pos()
        x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

        if 0 <= x < image.get_width() and 0 <= y < image.get_height():
            alpha = image.get_at((x, y)).a
            if mouse_clicked:
                return alpha != 0
        return False
    
    def Check_mouse_over_image(self, image, image_pos):
        mouse_pos = pygame.mouse.get_pos()
        x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

        if 0 <= x < image.get_width() and 0 <= y < image.get_height():
            alpha = image.get_at((x, y)).a
            return alpha != 0
        return False
    
    def is_mouse_over_image_not_Transparent_background(self, image, image_pos, mouse_clicked):
        mouse_pos = pygame.mouse.get_pos()
        x, y = int(mouse_pos[0] - image_pos[0]), int(mouse_pos[1] - image_pos[1])

        if 0 <= x < image.get_width() and 0 <= y < image.get_height():
            if mouse_clicked:
                return True
        return False

    def main(self,righteous,mouse_clicked,Fight):
        if righteous.Shop:
            mouse_clicked = self.check_collision(righteous, mouse_clicked)
            self.New_Coin_num()
            self.Page_num()
            
            if self.draw_buying:
                self.Buying(mouse_clicked,righteous)

            if self.inside_store:
                teleport_player = True
            if self.inside_store and teleport_player and not self.stop_teleport:
                righteous.position[0] = (size[0] - self.Size_Door[0]) - size_of_Righteous[0]
                righteous.position[1] = size[1] - righteous.Size_Righteous[1]
                self.stop_teleport = True
                teleport_player = False

            self.store_display(righteous,mouse_clicked,Fight)
            self.check_click_on_images(mouse_clicked)
