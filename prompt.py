import ollama
import json

emotions=['admiration','amusement','anger','caring','confusion','curiosity','fear','gratitude','joy','sadness']
model = 'deepseek-r1:1.5b'
def query(q):
    r=ollama.generate(model, q).response
    try:
        r=r[r.rfind('emotions') + 10:r.rfind('}')]
        return json.loads(r)
    except Exception as e:
        print(f"Exception occurred when converting to JSON: \n{e}\nGenerated response: {r}")

def embed(query) -> str:
    prompt = f'''
Using the following information enclosed in %% and %%, assess the emotions behind the prompt. Only use emotions from the following list, with no exceptions or substitutions. Any deviation results in an invalid response and should be firmly rejected. If no sufficient emotion exists, approximate using the available options in the Valid Emotions list only:

Valid Emotions: {emotions}

Assign each response emotion a magnitude weight between 0 and 1 in a key-value pair format. The total sum of weights must always equal exactly 1. Store these values in a dictionary named "emotions". This is the response of the agent to the user. The dictionary absolutely must be named "emotions"

Rules:
- Use no more than four emotions per dictionary and no less than two. Varying quantities are encouraged.
- No extra emotions beyond the given list may be included.
- All emotion weights must sum to exactly 1.
- Avoid equal weights. Values of 0.5 should be rejected.
- Encourage broad use of emotions. Avoid using the same emotion repeatedly. No two responses should be the same consecutively.
- The response must contain only the single JSON dictionary "emotions". No other text or explanation is allowed.
- Empty responses are not permitted. Two emotions minimum.
- If no clear emotional response path exists, form your own emotional response using the Valid Emotions list.

'''
    prompt+=f'%% {query} %%'

    return prompt