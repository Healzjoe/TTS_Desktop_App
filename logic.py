import os
import base64
from dotenv import load_dotenv
from google import genai
import pygame

load_dotenv()  # must come before the client

api_call_count = 0

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options={"api_version": "v1beta"}
)

pygame.mixer.init()


def generate_speech(text):
    interaction = client.interactions.create(
        model="gemini-3.8-flash-tts",
        input=[{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": text
            }]
        }],
        response_format={"type": "audio"},
        generation_config={
            "speech_config": [
                {"voice": "Kore"}
            ]
        }
    )

    audio_data = base64.b64decode(interaction.output_audio.data)

    return audio_data




def play_audio(audio_data):
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()  # releases the file (pygame 2.0.1+)

    with open("temp_audio.wav", "wb") as audio_file:
        audio_file.write(audio_data)

    pygame.mixer.music.load("temp_audio.wav")
    pygame.mixer.music.play()

def pause_audio():
    pygame.mixer.music.pause()

def resume_audio():
    pygame.mixer.music.unpause()

def stop_audio():
    pygame.mixer.music.stop()