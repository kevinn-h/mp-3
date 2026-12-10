import tkinter as tk

player = tk.Tk()
player.title("Mp3 Player")
player.geometry("400x200")



tk.Label(player, text="Top", bg="Green").pack(fill="x")
tk.Label(player, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(player, text="Bottom", bg="red").pack(fill="x")

player.mainloop()

