import pygame
import time

playlist = {
    "name": "Croissant song",
    "file": "croissant song.mp3"
}
pygame.init()
pygame.mixer.music.load(playlist["file"])
pygame.mixer.music.play()