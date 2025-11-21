import os
from dotenv import load_dotenv
from openai import OpenAI

class ASRProcess:
    def __init__(self):
        # Load from your global .env
        load_dotenv(dotenv_path="/Users/chaitanyadhir/Renan/databrewery/consent/.env")

        # Load the key from that file
        self.api_key = os.getenv("OPENAI_API_KEY")

        # Instantiate the client with the key
        self.client = OpenAI(api_key=self.api_key)

    def perform_asr(self, audio_path):
        with open(audio_path, "rb") as f:
            result = self.client.audio.transcriptions.create(
                model="gpt-4o-transcribe",
                file=f,
                response_format="text"
            )
        # result is a plain string when response_format="text"
        return result