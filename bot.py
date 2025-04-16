import prompt
import time
import os
from dotenv import load_dotenv

import speech

load_dotenv()
if(os.getenv('ACCEPTS_SPEECH')=='True'):
    print("Loading speech module...")
    speech.load()
    speech.main()
print("Loading text module...")
query = prompt.embed('hi, how have you been lately?')
start=time.time()
response = prompt.query(query)
end=time.time()
print(response)
print(f"Completed in {end-start:.2f} seconds")