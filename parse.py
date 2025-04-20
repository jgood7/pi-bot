import prompt
import time
import ast
import reply

def main(query:str):
    start = time.time()
    response = prompt.query(prompt.embed(query)) #Embed query into prompt, evaluate
    end = time.time()
    emotions={}
    for e in prompt.emotions:
        emotions[e]=0.
    for e in response:
        emotions[e]=response[e]
    print(f"Completed in {end - start:.2f} seconds. Processing verbal output..")
    reply.output(emotions)