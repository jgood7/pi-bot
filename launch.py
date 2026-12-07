import os
from dotenv import load_dotenv

from inputs import speech, text

load_dotenv()
print(os.getenv("ACCEPTS_SPEECH","false"))
ACCEPTS_SPEECH = os.getenv("ACCEPTS_SPEECH",False).lower()
print(ACCEPTS_SPEECH)
if ACCEPTS_SPEECH=="true":
    print("Loading speech module...")
    speech.main()
else:
    print("Using text module...")
    text.main()