#دي الواجهة الرسومية للبرنامج

import tkinter as tk
window = tk.Tk()
window.title("Smart Student Assistant")
window.geometry("1000x650")
window.configure(bg="#F3F0FF")

title_label = tk.Label(
    window,
    text="Smart Student Assistant",
    font=("Arial", 24, "bold"),
    bg="#F3F0FF",
    fg="#25204A"
)
title_label.pack(pady=20)

description_label = tk.Label(
    window,
    text="Organize your study life in one place",
    font=("Arial", 12),
    bg="#F3F0FF",
    fg="#666666"
)

description_label.pack()

window.mainloop()