from src.stt.transcribe import transcribe_audio


def test_transcribe():
    # coloca um áudio curto em inglês nessa pasta
    audio_file = "C:/Users/joaod/Downloads/audio-teste-audio-dube.mp3"
    result = transcribe_audio(audio_file, model_size="small")
    print("📝 Transcrição:", result["text"])


if __name__ == "__main__":
    test_transcribe()
