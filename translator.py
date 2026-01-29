import requests

def translate_text(text, target_lang, source_lang):
    """
    Translate text using the MyMemory API (Free, no API key required)
    """
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_lang}|{target_lang}"
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            return data["responseData"]["translatedText"]
        else:
            return f"❌ API Error: {response.status_code}"
    except Exception as e:
        return f"❌ Exception: {e}"


def main():
    print("\n🌍 LANGUAGE TRANSLATOR (Python + API Project)")
    print("---------------------------------------------")

    print("\nSupported Languages:")
    print("English = en")
    print("Hindi = hi")
    print("French = fr")
    print("Spanish = es")
    print("German = de")
    print("Arabic = ar")
    print("Telugu = te")
    print("Tamil = ta")
    print("Urdu = ur")

    text = input("\nEnter text to translate: ")
    source_lang = input("Enter SOURCE language code (example: en): ").lower()
    target_lang = input("Enter TARGET language code (example: hi): ").lower()

    print("\nTranslating...")
    output = translate_text(text, target_lang, source_lang)

    print("\n✅ Translated Text:", output)


if __name__ == "__main__":
    main()
