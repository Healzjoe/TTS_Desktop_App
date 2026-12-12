#install Gemini python library to use the GENAI
import tkinter as tk
from tkinter import filedialog
import pymupdf
import pytesseract  #allows Python to communicate with the Tesseract OCR engine.
from PIL import Image  # allows Python to work with images using Pillow

from logic import generate_speech, play_audio, pause_audio, resume_audio, stop_audio



root = tk.Tk()
root.title("PDF Text-To-Speech Reader")
root.geometry("850x650")
root.configure(bg="#0f172a")

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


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


#<............................play function...................>

def play_current_page():
    global is_paused

    if current_pdf is None:
        return

    if is_paused:
        resume_audio()
        is_paused = False
        play_button.config(text="⏸ Pause")
        play_button.config(command=pause_current_audio)
        return

    page_text = text_area.get("1.0", tk.END).strip()

    if not page_text:
        return

    audio_data = generate_speech(page_text)
    play_audio(audio_data)

    play_button.config(text="⏸ Pause")
    play_button.config(command=pause_current_audio)


def pause_current_audio():
    global is_paused

    pause_audio()
    is_paused = True
    play_button.config(text="▶ Resume")
    play_button.config(command=play_current_page)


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
play_button.config(command=play_current_page)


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


current_pdf = None
current_page = 0
is_paused = False

def open_pdf():
    file_path = filedialog.askopenfilename(
        title="Select a PDF",
        filetypes=[("PDF files", "*.pdf")]
    )

    if file_path:
        filename = file_path.split("/")[-1]
        self_filename_label.config(text=filename)

        global current_pdf, current_page
        current_pdf = pymupdf.open(file_path)
        current_page = 0

        display_page()
open_button.config(command=open_pdf)



def display_page():
    global current_page

    page = current_pdf[current_page]
    page_text = page.get_text()

    if not page_text.strip():
        pix = page.get_pixmap()   #Convert the PDF page into an image
        image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples) #Convert those pixels into a Pillow image...This creates an image that Tesseract can process
        page_text = pytesseract.image_to_string(image)

    text_area.config(state="normal")
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", page_text)
    text_area.config(state="disabled")

    page_label.config(text=f"Page {current_page + 1} of {len(current_pdf)}")


def next_page():
    global current_page, is_paused

    if current_pdf is None:
        return

    if current_page < len(current_pdf) - 1:
        stop_audio()
        is_paused = False

        current_page += 1
        display_page()

        play_button.config(text="▶ Play", command=play_current_page)
        play_current_page()


def previous_page():
    global current_page, is_paused

    if current_pdf is None:
        return

    if current_page > 0:
        stop_audio()
        is_paused = False

        current_page -= 1
        display_page()

        play_button.config(text="▶ Play", command=play_current_page)
        play_current_page()

next_button.config(command=next_page)
previous_button.config(command=previous_page)














root.mainloop()















