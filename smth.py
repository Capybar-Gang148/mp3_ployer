import pygame
from PIL import Image, ImageTk
import tkinter as tk
window = tk.Tk()
window.geometry("600x400")
window.title("MP3 Player")

pygame.mixer.init()

img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)


tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")
button_row = tk.Frame(window)
button_row.pack(pady=10)


pygame.mixer.init()
pygame.mixer.music.load("lalaland.mp3")

tk.Button(button_row, text="Chupa", command=window.destroy).pack(side="left", padx=5)
tk.Button(button_row, text="Cancel", command=window.destroy).pack(side="left", padx=5)
tk.Button(button_row, text="pleay deah nexteah musiceah", command=pygame.mixer.music.play).pack(side="left", padx=5)

def nope():
    pygame.mixer.music.load("Thats_So_True.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(100)

    img = Image.open("Thats_So_True.jpg")
    img = img.resize((400, 250))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic
nope()
window.mainloop()
pygame.mixer.music.play()
pygame.mixer.music.set_volume(100)


window.mainloop()

