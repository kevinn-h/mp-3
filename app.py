import pygame
import time

playlist = [
    {"name": "Croissant song",
    "file": "croissant song.mp3"},
    {"name": "fall",
    "file": "fall (ft. kasane teto).mp3"},
    {"name": "Deadlock",
    "file": "Song For Wemmbu _ DEADLOCK.mp3",}
]
pygame.init()
pygame.mixer.init()
def play_music():
    choice = input("what song do you want to play?")
    for song in playlist:
        if choice.lower() == song["name"].lower():
            pygame.mixer.music.load(song["file"])
            pygame.mixer.music.play()
            print(f"Now playing: {song['name']}")
            while pygame.mixer.music.get_busy():
                time.sleep(1)
play_music()