import pygame
import tkinter as tk

pygame.init()
pygame.mixer.init()

songs = [
    {
        "song_name": "Croissant song", "song_file":"croissant song.mp3", "image_file":"croissant.png"},
    {"song_name":"fall", "song_file":"fall (ft. kasane teto).mp3", "image_file":"kasane-teto.png"},
    {"song_name":"Deadlock", "song_file":"Song For Wemmbu _ DEADLOCK.mp3", "image_file":"Deadlock.png"},
    {"song_name": "BRILLIANT!!!", "song_file":"witty.mp3", "image_file": "witty.png"},
]

def play(song_file, song_name, image_file):
    pygame.mixer.music.load(song_file)
    pygame.mixer.music.play()
    now_playing.config(text="Now playing: " + song_name)
    img = tk.PhotoImage(file=image_file)
    album_art.config(image=img)
    album_art.image = img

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

for song in songs:
    tk.Button(
        kevonn,
        
        text=song["song_name"],
        width=25,
        bg="#1DB954",
        fg="black",
        relief="raised",
        font=("Arial", 11, "bold"),
        command=lambda f=song["song_file"], n=song["song_name"], i=song["image_file"]: play(f, n, i)
    ).pack(padx= 10,pady=10, anchor= "center")

kevonn.mainloop()