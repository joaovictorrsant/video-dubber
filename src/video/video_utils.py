import subprocess


def merge_audio_with_video(
    video_path: str,
    audio_path: str,
    output_path: str = "dubbed_video.mp4"
) -> str:
    """
    Junta o áudio dublado com o vídeo original
    (mantendo o vídeo, trocando o áudio).
    """

    command = [
        "ffmpeg",
        "-y",                      # sobrescreve sem perguntar
        "-i", video_path,
        "-i", audio_path,
        "-c:v", "copy",            # copia vídeo sem recodificar
        "-c:a", "aac",             # converte áudio para AAC
        "-b:a", "192k",            # bitrate do áudio
        "-map", "0:v:0",           # usa vídeo do primeiro input
        "-map", "1:a:0",           # usa áudio do segundo input
        "-shortest",               # termina no menor dos streams
        output_path
    ]

    subprocess.run(command, check=True)
    return output_path
