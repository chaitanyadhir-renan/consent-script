# from langdetect import detect, DetectorFactory

# class LanguageDetector:
#     def __init__(self):
#         # Ensures consistent results on each run
#         DetectorFactory.seed = 0  

#     def get_language(self, text: str) -> str:
#         """
#         Detects the language of the given text.
#         Returns ISO-639-1 language code (e.g., 'en', 'hi', 'es') or 'unknown'.
#         """
#         try:
#             return detect(text)
#         except:
#             return "unknown"
