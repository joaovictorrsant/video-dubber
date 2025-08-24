# src/tts/synthesize.py
from gtts import gTTS
from pydub import AudioSegment
import tempfile
import os


def synthesize_segments(segments, video_duration):
    """
    Gera áudio sincronizado por segmentos usando gTTS.
    :param segments: lista de segmentos [{start, end, text}]
    :param video_duration: duração total do vídeo (s)
    :return: caminho do áudio final
    """
    # Cria faixa de áudio em branco do tamanho do vídeo
    final_audio = AudioSegment.silent(duration=int(video_duration * 1000))

    for i, segment in enumerate(segments):
        start_time = int(segment["start"] * 1000)  # ms
        end_time = int(segment["end"] * 1000)      # ms

        # cria arquivo temporário sem manter aberto
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tmp.close()

        # gera áudio com gTTS
        tts = gTTS(segment["text"], lang="pt")
        tts.save(tmp.name)

        # carrega no pydub
        tts_audio = AudioSegment.from_file(tmp.name, format="mp3")

        # agora já pode apagar no Windows
        os.unlink(tmp.name)

        # ajusta duração para caber no intervalo do vídeo
        target_duration = end_time - start_time
        if len(tts_audio) > target_duration:
            speed = len(tts_audio) / target_duration
            tts_audio = tts_audio.speedup(playback_speed=speed)
        elif len(tts_audio) < target_duration:
            silence = AudioSegment.silent(
                duration=target_duration - len(tts_audio)
            )
            tts_audio += silence

        # insere o áudio no ponto certo
        final_audio = final_audio.overlay(tts_audio, position=start_time)

    # exporta o áudio final dublado
    output_path = "dubbed_audio.mp3"
    final_audio.export(output_path, format="mp3")
    return output_path
