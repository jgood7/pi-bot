import os
from dotenv import load_dotenv

from inputs import speech, text

load_dotenv()
ACCEPTS_SPEECH = bool(os.getenv("ACCEPTS_SPEECH",False))
if ACCEPTS_SPEECH:
    print("Loading speech module...")
    speech.main()
else:
    print("Using text module...")
    text.main()