import pygame
import tkinter as tk

pygame.init()
pygame.mixer.init()

kevonn = tk.Tk()
kevonn.title("Phonkify")
kevonn.geometry("330x560")
kevonn.configure(bg="#121212")

album_art = tk.Label(kevonn, bg="#121212")
album_art.pack(pady=25)

now_playing = tk.Label(
    kevonn,
    text="Choose a song",
    bg="#121212",
    fg="white",
    font=("Arial", 14, "bold")
)
now_playing.pack(pady=15)

def play(song_file, song_name, image_file):
    pygame.mixer.music.load(song_file)
    pygame.mixer.music.play()
    now_playing.config(text="Now playing: " + song_name)
    img = tk.PhotoImage(file=image_file)
    album_art.config(image=img)
    album_art.image = img

songs = [
    ("Croissant song", "croissant song.mp3", "croissant.png"),
    ("fall", "fall (ft. kasane teto).mp3", "kasane-teto.png"),
    ("Deadlock", "Song For Wemmbu _ DEADLOCK.mp3", "Deadlock.png")
]

for name, file, image in songs:
    tk.Button(
        kevonn,
        text=name,
        width=25,
        bg="#1DB954",
        fg="black",
        relief="flat",
        font=("Arial", 11, "bold"),
        command=lambda f=file, n=name, i=image: play(f, n, i)
    ).pack(pady=10)

kevonn.mainloop()