import os
from dotenv import load_dotenv

from inputs import speech, text

load_dotenv()
if(os.getenv('ACCEPTS_SPEECH').lower()=='true'):
    print("Loading speech module...")
    speech.main()
else:
    print("Using text module...")
    text.main()