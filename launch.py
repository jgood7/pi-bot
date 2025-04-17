import prompt
import time
import os
from dotenv import load_dotenv

import speech,text

load_dotenv()
if(os.getenv('ACCEPTS_SPEECH').lower()=='true'):
    print("Loading speech module...")
    speech.load()
    speech.main()
else:
    print("Using text module...")
    text.main()