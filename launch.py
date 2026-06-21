import os
import subprocess
import tkinter as tk
from tkinter import messagebox

FLASH_EXE = r"flash.exe"
GAMES_DIR = "Games"
APPDB = "appdb.txt"

games = {}

def load_titles():
    titles = {}

    if not os.path.isfile(APPDB):
        messagebox.showerror("Error", f"{APPDB} not found")
        return titles

    with open(APPDB, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" not in line:
                continue

            pid, title = line.split("=", 1)
            pid = pid.strip()
            title = title.strip()

            book = os.path.join(
                GAMES_DIR, pid, "MainMenu", "pcdebug.swf"
            )

            inno = os.path.join(
                GAMES_DIR, pid, "MainMenu", "InnoTitleEntry.swf"
            )

            swf = None

            if os.path.isfile(book):
                swf = book
            elif os.path.isfile(inno):
                swf = inno

            if swf:
                titles[title] = swf

    return titles

def launch():
    sel = listbox.curselection()

    if not sel:
        return

    title = listbox.get(sel[0])
    swf = games[title]

    try:
        subprocess.Popen([FLASH_EXE, swf])
    except Exception as e:
        messagebox.showerror("Launch Error", str(e))

root = tk.Tk()
root.title("VReaderEmu")
root.geometry("500x400")

listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True, padx=10, pady=10)

btn = tk.Button(root, text="Launch", command=launch)
btn.pack(pady=5)

games = load_titles()

for title in sorted(games):
    listbox.insert(tk.END, title)

root.mainloop()