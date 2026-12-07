from json import JSONDecodeError

import ollama
import json
import os

emotions=['admiration','amusement','anger','caring','confusion','curiosity','fear','gratitude','joy','sadness']
model = 'deepseek-r1:1.5b'
def query(q):
    MAX_RETRIES=int(os.getenv('MAX_RETRIES',2))
    r=None

    emotion_schema = {
        "type": "object",
        "properties": {
            emotion: {
                "type": "number",
                "minimum": 0.0,
                "maximum": 1.0
            }
            for emotion in emotions
        },
        "required": emotions,
        "additionalProperties": False
    }

    for attempt in range(MAX_RETRIES):
        try:
            r = ollama.generate(
                model=model,
                prompt=q,
                format=emotion_schema,
                options={
                    "temperature": 0
                }
            )
            return sanitize(r.response)
        except Exception as e:
            print(f"Exception occurred when converting to JSON: \n{e}\nGenerated response: {r}\nAttempt {attempt+1}")

def embed(query) -> str:
    prompt = '''
    EXAMPLE ONLY:
"emotions": { "joy": 0.65, "curiosity": 0.48 }
'''
    prompt+=f'''
Only respond using the JSON dictionary format like the example above. Do NOT return any explanations or extra text. Do not adjust the answer based on the particular emotions listed above. They are only an example of the format.
Use only these emotions: {emotions}
Return your response emotions, not a detection of the input. Each may have a magnitude of up to 1.0 exactly. One dominant emotion must exist.
Your name is Mercury. You are capable of the full range of emotions listed.
Base the response on the content below enclosed in %% and %%. Stronger responses deserve a higher value.

'''

    prompt+=f'%% {query} %%'

    return prompt

def sanitize(response) -> dict:

    print("Enter sanitize as:",response)
    #Send string through as dict
    if isinstance(response, str):
        response = json.loads(response)

    if not isinstance(response,dict):
        raise ValueError("Expected JSON dict")

    print("Response in sanitize:",response)

    try:
        sanitized = {}
        for entry in response:
            if entry.strip() in emotions:
                sanitized[entry.strip()]=response[entry]
            else:
                print(f'Deleted entry {entry.strip()}. Not a valid emotion.')
        return sanitized
    except JSONDecodeError as e:
        raise Exception("Received string when expecting list or dict formats. No nested dict.")
    except Exception as e:
        raise Exception(e)
