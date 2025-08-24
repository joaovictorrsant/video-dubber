import subprocess
import os


def extract_audio(video_path: str, output_path: str = "temp_audio.wav") -> str:
    """
    Extrai o áudio de um vídeo usando ffmpeg.
    Retorna o caminho do arquivo de áudio extraído.
    """
    if os.path.exists(output_path):
        os.remove(output_path)

    command = [
        "ffmpeg", "-i", video_path, "-vn",  # -vn remove o vídeo

        # formato compatível com STT
        "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
        output_path, "-y"
    ]
    subprocess.run(command, check=True)
    return output_path
