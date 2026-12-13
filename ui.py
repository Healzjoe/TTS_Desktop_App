import tkinter as tk


root = tk.Tk()
root.title("PDF Text-To-Speech Reader")
root.geometry("850x650")
root.configure(bg="#0f172a")


# HEADER
header = tk.Frame(root, bg="#0f172a")
header.pack(fill="x", padx=20, pady=20)

title = tk.Label(
    header,
    text="PDF Reader",
    bg="#0f172a",
    fg="#f1f5f9",
    font=("Segoe UI", 20, "bold")
)
title.pack(side="left")

open_button = tk.Button(
    header,
    text="Open PDF",
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=16,
    pady=8
)
open_button.pack(side="right")


# PDF INFORMATION
info = tk.Frame(root, bg="#0f172a")
info.pack(fill="x", padx=20, pady=5)

self_filename_label = tk.Label(
    info,
    text="No PDF Selected",
    bg="#0f172a",
    fg="#94a3b8",
    font=("Segoe UI", 10)
)
self_filename_label.pack(side="left")

page_label = tk.Label(
    info,
    text="Page 0 of 0",
    bg="#0f172a",
    fg="#94a3b8"
)
page_label.pack(side="right")



# NAVIGATION CONTROLS
controls = tk.Frame(root, bg="#0f172a")
controls.pack(fill="x", padx=20, pady=15)

previous_button = tk.Button(
    controls,
    text="Previous Page",
    bg="#334155",
    fg="white",
    relief="flat",
    padx=15,
    pady=8
)
previous_button.pack(side="left")

next_button = tk.Button(
    controls,
    text="Next Page",
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=15,
    pady=8
)
next_button.pack(side="right")

play_button = tk.Button(
    controls,
    text="▶ Play",
    bg="#16a34a",
    fg="white",
    relief="flat",
    padx=20,
    pady=8
)
play_button.pack(side="left", padx=10)


# PDF TEXT CONTAINER
container = tk.Frame(root, bg="#1e293b")
container.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=12
)

scrollbar = tk.Scrollbar(container)
scrollbar.pack(side="right", fill="y")

text_area = tk.Text(
    container,
    wrap="word",
    font=("Georgia", 13),
    bg="#1e293b",
    fg="#f1f5f6",
    relief="flat",
    padx=15,
    pady=15,
    yscrollcommand=scrollbar.set,
    state="disabled"
)
text_area.pack(fill="both", expand=True)

scrollbar.config(command=text_area.yview) #lets the scrollbar control the text area.