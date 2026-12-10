import tkinter as tk
import pygame
import threading
import time

player = tk.Tk()
player.title("Mp3 Player")
player.geometry("400x200")



tk.Label(player, text="Top", bg="Green").pack(fill="x")
tk.Label(player, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(player, text="Bottom", bg="red").pack(fill="x")

player.mainloop()


def playmusic(Mp3File):
    pygame.mixer.init()
    pygame.mixer.music.load(Mp3File)
    