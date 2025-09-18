from deep_translator import GoogleTranslator

inserted_text = input("Enter the text to be translated: ")
target_lang = input("Enter the target language code (ex: 'fr' for french, 'tr' for turkish): ").strip()

translated_text = GoogleTranslator(source='auto', target=target_lang).translate(inserted_text)

print(f"Translation ({target_lang}): {translated_text}")