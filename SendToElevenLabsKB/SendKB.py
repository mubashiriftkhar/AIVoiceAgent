from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv
import os

load_dotenv()
elevenLabs=ElevenLabs(
    api_key=os.getenv("ElevenLabsKey")
)