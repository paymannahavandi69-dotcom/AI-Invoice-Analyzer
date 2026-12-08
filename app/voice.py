import asyncio
import edge_tts

async def text_to_speech(text: str, output_file: str = "response.mp3") -> str:
    communicate = edge_tts.Communicate(text, "en-US-AriaNeural")
    await communicate.save(output_file)
    return output_file

def generate_audio(text: str) -> str:
    return asyncio.run(text_to_speech(text))
