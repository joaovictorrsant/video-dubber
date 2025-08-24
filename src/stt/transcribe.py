# src/stt/transcribe.py
import whisper


def transcribe_audio(audio_path: str, model_size: str = "small"):
    """
    Transcreve um áudio usando Whisper.
    Retorna texto completo e os segmentos com timestamps.
    """
    model = whisper.load_model(model_size)
    result = model.transcribe(audio_path, language="en")

    return {
        "text": result["text"],
        "segments": result["segments"]  # lista com start, end, text
    }
