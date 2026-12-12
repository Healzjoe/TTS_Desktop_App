# PDF Text-to-Speech Reader

A Python desktop app that reads a PDF aloud. It extracts the text from each page, converts it to speech with Google's Gemini Text-to-Speech API, and plays it back, so a PDF becomes a free audiobook.

<<<<<<< HEAD
![App screenshot](screenshot_Text_To_Speech.png)
=======
>>>>>>> a93a386 (updateing README)

[Watch the demo](https://youtu.be/0zyBB0B6dck)

## Features

- Open a PDF and read it page by page
- Extract selectable text with PyMuPDF
- Read scanned pages with OCR (Tesseract)
- Convert text to speech with the Gemini API
- Play, pause, and resume the audio
- Move between pages with Next and Previous
- Stay responsive: OCR and speech generation run in background threads
- Start playing quickly: each page is split into chunks that are converted and played in order, and the first chunk of a page is prepared in advance
- Reuse generated audio during a session, so replaying a page makes no new API calls
- Show a clear message if the speech service fails

## Built With

- Python and Tkinter
- PyMuPDF
- Tesseract OCR and pytesseract
- Pillow
- Google Gemini API (`google-genai`)
- pygame
- python-dotenv

## Requirements

- Python 3.10 or later
- A Google Gemini API key
- An internet connection
- Tesseract OCR (only needed for scanned PDFs)

## Installation

1. Clone or download this repository and open a terminal in the project folder.

2. Install the dependencies:

   ```bash
   pip install pymupdf pytesseract Pillow google-genai pygame python-dotenv
   ```

3. If you want to read scanned PDFs, install Tesseract OCR. On Windows, use the installer from the [UB Mannheim page](https://github.com/UB-Mannheim/tesseract/wiki). Keep the default install folder.

4. If Tesseract is installed somewhere else, update this line in `main.py`:

   ```python
   pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
   ```

## Set Up the API Key

Create a file named `.env` in the project folder and add your key:

```
GEMINI_API_KEY=your_api_key_here
```

The app loads it with python-dotenv.

**Security:** never share your API key or commit your `.env` file. Add it to `.gitignore` (see below).

## Run the App

```bash
python main.py
```

## How to Use

1. Click **Open PDF** and choose a file. The first page's text appears. A scanned page shows "Reading this scanned page" until OCR finishes.
2. Click **Play** to hear the current page. The button shows "Loading..." while the first piece of audio is prepared.
3. Click **Pause** and **Resume** to control playback.
4. Use **Next Page** and **Previous Page** to move around. Changing page, or opening another PDF, stops the current audio.

## How It Works

1. PyMuPDF reads the text of the current page. If the page has no text, the page is rendered as an image and Tesseract reads it in a background thread.
2. The text is split into chunks at sentence ends. The first chunk is short, so playback can start sooner.
3. Background threads send the chunks to the Gemini API. Finished audio goes into a queue, and the Tkinter window collects it every 100 ms.
4. pygame plays the chunks one after another, while later chunks are still being converted.
5. Generated audio is cached in memory for the session.

## Settings

At the top of `main.py`:

| Setting | Meaning |
|---|---|
| `PREFETCH` | Prepare the first chunk of a page in the background. Set to `False` to save API calls. |
| `PREFETCH_DELAY_MS` | How long a page must stay open before it is prepared. |
| `OCR_DPI` | Sharpness of scanned pages sent to Tesseract. Higher is slower but more accurate. |

In `logic.py`, `split_into_chunks(text, first_max=400, max_chars=1500)` controls the chunk sizes.

## Notes and Limitations

- Speech generation needs an internet connection and a valid Gemini API key.
- Each page uses several API calls (one per chunk), so free-tier quotas can run out faster. Check Google's current quotas and pricing.
- There can be a short pause between chunks.
- There is no Stop button yet. Playback stops when you change page or open another PDF.
- The audio cache lives in memory and is cleared when the app closes.
- OCR quality depends on how clear the scan is.

## Suggested `.gitignore`

```
.env
__pycache__/
venv/
```

## Future Improvements

- Add a Stop button and a voice selector
- Save generated audio between sessions
- Export a whole PDF as an audio file
- Improve the handling of very large documents

## What I Learned

Building this project helped me practise extracting text from PDFs, using OCR for scanned documents, connecting a Python app to an external API, controlling audio playback, and building a desktop interface with Tkinter. I also learned why slow work, like API calls and OCR, has to run in background threads so the window does not freeze.

## Reflection

The most challenging part was connecting the different pieces: extracting PDF text, generating speech through the API, and controlling audio playback. Scanned PDFs added OCR as another step. The long wait before audio started was also hard to fix, and it taught me to split the work into smaller chunks and prepare them in the background.

The basic PDF extraction and the interface were more straightforward once the main pieces were in place.

If I continued improving the project, I would add a Stop button, save generated audio between sessions, and let the user choose a voice.

My biggest learning was understanding how Python can combine external APIs and different libraries to turn a document into something a user can listen to.
