import os
import sys
current_script_path = os.path.dirname(os.path.abspath(__file__))
project_root_path = os.path.dirname(current_script_path)
os.chdir(project_root_path)
sys.path.append(current_script_path)
from Intro_Video import *
import threading
video_thread = threading.Thread(target=play_intro_video, args=("movies_and_Audio//video_clip_Start.mp4", "movies_and_Audio//temp_audio.wav"))
video_thread.start()
import pygame
from Coin import Coin
from Shop import Shop
from Locker import Locker
from Global_State import information_sharing, screen, size
from Battle_Area import *
from Boss_Baby import *
from Player import Righteous
from Settings_Manager import Settings, create_buttons, handle_events, draw_buttons

pygame.init()

clock = pygame.time.Clock()

pygame.display.set_caption("הצדיק - דודו סטודיו")

size_of_Righteous = [screen_info.current_w / 5, screen_info.current_h / 3]

DODO_GAMES_ICON_256_Image = pygame.image.load("Photos\\icons\\DODO_GAMES_ICON_256_Png.png")

Righteous_boy_standing = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_standing.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
Righteous_Image_Left = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_left.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1])))
Righteous_Image_Right = pygame.transform.scale(pygame.image.load("Photos\\righteous\\righteous_boy_Style_1\\righteous_boy_walking_right.png").convert_alpha(), (int(size_of_Righteous[0]), int(size_of_Righteous[1] )))
shofar_bullet = pygame.transform.scale(pygame.image.load("Photos\\battles\\bullets\\shofar.png").convert_alpha(), (size[0] / 30, size[1] / 20))

pygame.display.set_icon(DODO_GAMES_ICON_256_Image)

mondo_image = pygame.image.load("Photos\\Shop\\Battle\\monsters\\mondo\\mondo.png")
mondo_image_pos = (size[0] - mondo_image.get_width(), size[1] - mondo_image.get_height())

Mondo_battle = pygame.transform.scale(pygame.image.load("Photos\\battles\\Mondo_battle\\main_picture_Mondo.png"), (size[0],size[1]))

Fps_limit = 144
running = True
mouse_pressed = False
mouse_clicked = False
mouse_clicked_one = False

def Update_skin():
    if information_sharing.Update_pictures:
        righteous.Image_standing = information_sharing.standing
        righteous.Righteous_Image_Left = information_sharing.walking_left
        righteous.Righteous_Image_Right = information_sharing.walking_right
        information_sharing.Update_pictures = False

settings = Settings()
buttons = create_buttons(settings)
changing_key = None

righteous = Righteous(settings)
righteous.New_Coin_num("read", 0)
information_sharing.Updating_photos(-1)
Update_skin()

shop = Shop()
fight = Fight()
locker = Locker()

information_sharing.game_loaded = True
player_in_coin_area = not(righteous.Shop or righteous.open_closet or righteous.Battle_complex or fight.Fight_With_mondo or information_sharing.Fight_With_baby_boss)

while running:
    mouse_clicked = False
    mouse_clicked_one = False
    player_in_coin_area = not(righteous.Shop or righteous.open_closet or righteous.Battle_complex or fight.Fight_With_mondo or information_sharing.Fight_With_baby_boss)
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_pressed = True
                if mouse_clicked_one:
                    mouse_clicked_one = False
                elif not mouse_clicked_one:
                    mouse_clicked_one = True
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and mouse_pressed:
                mouse_pressed = False
                mouse_clicked = True
        if event.type == pygame.KEYDOWN and event.key == settings.get_key("settings") and changing_key is None:
            if player_in_coin_area:
                righteous.settings_open = not righteous.settings_open

        if righteous.settings_open:
            changing_key = handle_events(event, buttons, settings, changing_key)
            continue
        if righteous.settings_open:
            changing_key = handle_events(event, buttons, settings, changing_key)

    if righteous.Shop:
        shop.main(righteous, mouse_clicked_one,fight)
        Update_skin()

    elif righteous.open_closet:
        locker.main(righteous,mouse_clicked,fight,shop)
        Update_skin()

    elif righteous.Battle_complex:
        fight.main(righteous,mouse_clicked_one,shop)
        righteous.Inventory_Draw((255,255,255))

    elif fight.Fight_With_mondo:
        main_spawn_mondo(righteous,mouse_clicked,fight,shop)
        righteous.main_shot(mouse_clicked_one,mouse_pos)

    elif information_sharing.Fight_With_baby_boss:
        main_baby_boss(righteous,shop,fight)
        righteous.main_shot(mouse_clicked_one,mouse_pos)

    else:
        if righteous.settings_open:
            screen.fill((50, 50, 50))
            font = pygame.font.SysFont(None, 48)
            draw_buttons(screen, buttons, font)
        else:
            screen.fill((0, 0, 0))
            righteous.Inventory_Draw((255,255,255))
            Coin.Coin_spawn(righteous)
            righteous.righteous_move(shop,righteous,fight)

    pygame.display.flip()
    clock.tick(information_sharing.Fps_limit)

pygame.quit()