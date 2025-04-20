from json import JSONDecodeError

import ollama
import json
import os

emotions=['admiration','amusement','anger','caring','confusion','curiosity','fear','gratitude','joy','sadness']
model = 'deepseek-r1:1.5b'
def query(q):
    MAX_RETRIES=int(os.getenv('MAX_RETRIES',2))
    for attempt in range(MAX_RETRIES):
        try:
            r=ollama.generate(model, q).response
            r=r[r.find('</think>')+10:]
            return sanitize(r)
        except Exception as e:
            print(f"Exception occurred when converting to JSON: \n{e}\nGenerated response: {r}\nAttempt {attempt+1}")

def embed(query) -> str:
    prompt = '''
    EXAMPLE ONLY:
"emotions": { "joy": 0.6, "curiosity": 0.4 }
'''
    prompt+=f'''
Only respond using the JSON dictionary format like the example above. Do NOT return any explanations or extra text. Do not adjust the answer based on the particular emotions listed above. They are only an example of the format.
Use only these emotions: {emotions}
Return 2 to 4 emotions. Each may have a weight of up to 1.0 exactly. Exactly one emotion must be greater than any other.
Your name is Mercury. You are friendly with the user under normal circumstances but capable of the full range of emotions.
Base the response on the content below enclosed in %% and %%. Stronger responses deserve a higher value.

'''

    prompt+=f'%% {query} %%'

    return prompt

def sanitize(response) -> dict:
    try:
        sanitized = {}
        if not isinstance(response,dict):
            response = response.replace('\n','')
            if '{' in response and '}' in response:
                response=response[response.find('{'):]
                if response.rfind('}')<len(response)-1:
                    response=response[:response.rfind('}')]
            response=response.strip()
            if response.startswith('[') and not response.startswith('[{') and ':' in response:
                response = response.replace('[','{')
                response = response.replace(']', '}')
            response = json.loads(response)
        if isinstance(response,list):
            if len(response)==1:
                response = json.loads(str(response[1:-1]).strip())
            else:
                response_new = {response[i]: response[i + 1] for i in range(0, len(response), 2)}
                response = response_new
        for entry in response:
            if entry.strip()=='emotions':
                return sanitize(response['emotions'])
            if entry.strip() in emotions:
                sanitized[entry.strip()]=response[entry]
            else:
                print(f'Deleted entry {entry.strip()}. Not a valid emotion.')
        return sanitized
    except Exception as e:
        raise Exception(e)
    except JSONDecodeError as e:
        raise Exception("Received string when expecting list or dict formats. No nested dict.")