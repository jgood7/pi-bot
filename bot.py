import prompt
import time

query = prompt.embed('hi buddy, how are you today?')
start=time.time()
response = prompt.query(query)
end=time.time()
print(response)
print(f"Completed in {end-start:.2f} seconds")