# main.py
import ffmpeg
from src.audio.audio_utils import extract_audio
from src.stt.transcribe import transcribe_audio
from src.translate.translate import translate_text
from src.tts.synthesize import synthesize_segments
from src.video.video_utils import merge_audio_with_video


def get_video_duration(path: str) -> float:
    """
    Retorna a duração de um vídeo em segundos
    """
    probe = ffmpeg.probe(path)
    return float(probe["format"]["duration"])


def main(video_path: str):
    print("🎬 Extraindo áudio...")
    audio_path = extract_audio(video_path)

    print("📝 Transcrevendo...")
    result = transcribe_audio(audio_path)

    print("🌍 Traduzindo segmentos...")
    translated_segments = []
    for seg in result["segments"]:
        translated_text = translate_text(seg["text"])
        translated_segments.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": translated_text
        })

    print("🔊 Gerando áudio dublado sincronizado...")
    video_duration = get_video_duration(video_path)
    print(video_duration)
    dubbed_audio = synthesize_segments(translated_segments, video_duration)

    print("🎥 Mesclando áudio e vídeo...")
    final_video = merge_audio_with_video(video_path, dubbed_audio)

    print(f"✅ Vídeo dublado gerado: {final_video}")

    print("🎬 Extraindo áudio...")
    audio_path = extract_audio(video_path)

    print("📝 Transcrevendo...")
    result = transcribe_audio(audio_path)

    print("🌍 Traduzindo segmentos...")
    translated_segments = []
    for seg in result["segments"]:
        translated_text = translate_text(seg["text"])
        translated_segments.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": translated_text
        })

    print("🔊 Gerando áudio dublado sincronizado...")
    dubbed_audio = synthesize_segments(translated_segments, video_duration)

    print("🎥 Mesclando áudio e vídeo...")
    final_video = merge_audio_with_video(video_path, dubbed_audio)

    print(f"✅ Vídeo dublado gerado: {final_video}")


if __name__ == "__main__":
    main("C:/Users/joaod/Downloads/video-teste-audio-dube.mp4")
