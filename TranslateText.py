# pip install azure-ai-translation-text
from azure.core.credentials import AzureKeyCredential
from azure.ai.translation.text import TextTranslationClient

endpoint = "https://akkitranslateservice.cognitiveservices.azure.com/"
key = ""

credential = AzureKeyCredential(key)
client = TextTranslationClient(endpoint=endpoint, credential=credential)

input = "Hello Everyone, How are you?"

body = [
    {
        "text": input
    }
]

response = client.translate(body=body, to_language=["en", "gu"])

transliteration_result = client.transliterate(
    body=[input],
    language="ko",
    from_script="Kore",
    to_script="Latn"
)

latin_transliteration = transliteration_result[0].text

detected_lang = response[0]["detectedLanguage"]
print(f"Detected Language: {detected_lang['language']} (Score: {detected_lang['score']:.2f})")

print("\n=== Translation & Transliteration Output ===")
for translation in response[0].translations:
    print(f"\n→ {translation.to.upper()}: {translation.text}")

print(f"\n Transliteration (Latin Script): {latin_transliteration}")


'''
OUTPUT:

Detected Language: en (Score: 0.80)

=== Translation & Transliteration Output ===

→ EN: Hello Everyone, How are you?

→ GU: હેલો એવરીવન, કેમ છો?

 Transliteration (Latin Script): Hello Everyone, How are you?
'''