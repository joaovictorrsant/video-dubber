from src.translate.translate import translate_text


def test_translate():
    text = "Hello, my name is John. What's your name?"
    result = translate_text(text, target_lang="pt")
    print("🌍 Tradução:", result)


if __name__ == "__main__":
    test_translate()
