import pygame
from moviepy.editor import VideoFileClip
import numpy as np
from Global_State import information_sharing, screen, size

pygame.init()

clock = pygame.time.Clock()
volume = 0.1
game_loaded = False
load_str = ""

def video_frame_to_surface(frame):
    resized_frame = pygame.transform.scale(pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2))), size)
    return resized_frame

def play_intro_video(video_path,Audio_path):
    video_clip = VideoFileClip(video_path)

    Audio = pygame.mixer.Sound(Audio_path)
    Audio.set_volume(volume)
    Audio.play()

    for frame in video_clip.iter_frames(fps=24):
        pygame.event.pump()
        screen.blit(video_frame_to_surface(frame), (0, 0))
        last_frame = frame
        pygame.display.flip()
        clock.tick(24)
    screen.blit(video_frame_to_surface(last_frame), (0, 0))
    pygame.display.update()
    while not information_sharing.game_loaded:
        screen.blit(video_frame_to_surface(last_frame), (0, 0))
        pygame.display.update()
        clock.tick(30)
