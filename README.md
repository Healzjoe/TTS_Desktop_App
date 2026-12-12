# PDF Text-to-Speech Reader
![Text_To_Speech Demo.JPG](../../Text_To_Speech%20Demo.JPG)
A Python desktop application that extracts text from PDF documents and
converts it into speech using Google's Gemini Text-to-Speech API.

The application is built with Tkinter and lets you listen to a PDF page
by page.

## Features

-   Open and read PDF documents.
-   Extract selectable text using PyMuPDF.
-   Use OCR with Tesseract for scanned PDF pages.
-   Generate speech from extracted text using the Gemini API.
-   Play, pause, and resume generated audio.
-   Navigate to the next and previous pages.
-   Automatically play the page when navigating.
-   Cache generated audio during the current application session to
    reduce repeated API requests.

## Technologies Used

-   Python
-   Tkinter
-   PyMuPDF
-   Tesseract OCR
-   Pytesseract
-   Pillow
-   Google Gemini API (`google-genai`)
-   Pygame
-   python-dotenv

## Requirements

-   Python 3.10 or later
-   A Google Gemini API key
-   Tesseract OCR installed on your computer (needed for scanned PDFs)

## Installation

1.  Clone or download this repository.
2.  Open a terminal in the project folder.
3.  Install the Python dependencies:

``` bash
pip install pymupdf pytesseract Pillow google-genai pygame python-dotenv
```

4.  Install [Tesseract OCR](https://github.com/tesseract-ocr/tesseract).
5.  If necessary, update the Tesseract executable path in `main.py` to
    match your installation.

## Configure the Gemini API Key

Create a file named `.env` in the project folder and add your Gemini API
key:

``` env
GEMINI_API_KEY=your_api_key_here
```

The application loads this key using `python-dotenv`.

**Security:** Do not share your API key or commit your `.env` file to
GitHub. Add `.env` to your `.gitignore` file.

## Run the Application

Run the main Python file:

``` bash
python main.py
```

## How to Use

1.  Launch the application.
2.  Click **Open PDF** and choose a PDF document.
3.  The application displays the extracted text for the current page.
4.  Click **Play** to generate and listen to the page's speech.
5.  Use **Pause** and **Resume** to control playback.
6.  Use **Next Page** and **Previous Page** to navigate. The application
    stops the current audio and starts the selected page.
7.  Audio generated for a page is cached in memory during the current
    session, so revisiting that page can reuse its audio.

## Notes and Limitations

-   Speech generation requires an internet connection and a valid Gemini
    API key.
-   Gemini API usage is subject to Google's current quotas and pricing.
-   The first time a page is played, the application must wait for the
    API to generate its audio.
-   Audio caching is temporary and is cleared when the application
    closes.
-   Audio generation currently runs synchronously, so the Tkinter window
    may become temporarily unresponsive while waiting for the API
    response.
-   OCR is used when a PDF page does not contain extractable text. OCR
    quality depends on the scanned page's clarity and layout.

## Future Improvements

-   Run speech generation in a background thread so the interface
    remains responsive.
-   Add clearer loading and error messages during audio generation.
-   Improve handling of large PDF documents.
-   Consider saving generated audio between application sessions.

## Demo

Add a link to your screen-recording demo here:

`Watch the demo https://youtu.be/0zyBB0B6dck`

## What I Learned

Building this project helped me practise working with Python libraries,
extracting text from PDF files, handling scanned documents with OCR, and
connecting a Python application to an external API. I also gained
experience controlling audio playback and building a desktop interface
with Tkinter.

## Reflection

The most challenging part was connecting the different pieces:
extracting PDF text, generating speech through the API, and controlling
audio playback. Working with scanned PDFs also introduced OCR as an
additional step.

The basic PDF extraction and interface work were more straightforward
once the main pieces were in place.

If I continued improving the project, I would move audio generation into
a background thread so the interface would remain responsive while the
API is working. I would also improve the loading feedback and make audio
caching persistent.

My biggest learning was understanding how Python can combine external
APIs and different libraries to turn a document into something a user
can listen to.
