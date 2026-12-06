# import waveforms

def output(emotions):
    e=[]
    for emotion in emotions.items():
        if emotion[1]>0:
            e.append((emotion))
    e=sorted(e,key=lambda x: x[1], reverse=True)
    keys, values = map(list, zip(*e))
    print(keys,values)
    if len(keys)==0:
        print("Neutral.")
    else:
        print(f"Dominant Emotion: {keys[0]} with a weight of {values[0]}. Total emotions: {len(keys)}.")