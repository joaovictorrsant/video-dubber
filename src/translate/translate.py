from deep_translator import GoogleTranslator


def translate_text(text: str, target_lang: str = "pt") -> str:
    """
    Traduz o texto para o idioma desejado usando GoogleTranslator.

    Args:
        text (str): Texto de entrada (em inglês, por exemplo).
        target_lang (str): Código do idioma de destino (padrão: 'pt').

    Returns:
        str: Texto traduzido.
    """
    try:
        translator = GoogleTranslator(source="auto", target=target_lang)
        translated = translator.translate(text)
        return translated
    except Exception as e:
        print(f"❌ Erro na tradução: {e}")
        return text
