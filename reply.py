# import waveforms

def output(emotions):
    #Sort and retain all emotions of weight >=0.2, scrap negligible emotions
    e=sorted(
        ((emotion, weight) for emotion, weight in emotions.items() if weight>=0.2),
        key=lambda x: x[1], reverse=True
    )

    if not e:
        print("Neutral.")
    else:
        print("Captured: ",e)
        print(f"Dominant Emotion: {e[0][0]} with a weight of {e[0][1]}. Total emotions: {len(e)}.")

    response = None
    '''
    We want to express the emotional output in a few ways:
        **Pitch, Amplitude, Duration, WaveType**
    
    Pitch and amplitude exist as np arrays of variable length. Each operates independently within 
    duration d.
    
    Amplitudes and pitches interpolate through their bounds with a 0 min clip,
    so negative values assert a low bass growl or a moment of silence during their 0-clipping.
    
    Each dominant emotion has its own base tonality and drafted wave to start.
    Follow-up emotions influence the existing curve in their own unique ways reminiscent
    of their dominant patterns.
    
    Wave usage (of 11):
    
    Saw:        2
    Sine:       2
    Square:     3
    Triangle:   4
    
    '''
    #Switch case dominant emotion
    match e[0][0]:
        case "admiration":
            # Amplitude: Mild
            # Pitch: Low->Medium->High
            # Wave: Sine
            # Notes: Wonder, "ooh"/"aah"
            print("Admiration")
        case "amusement":
            # Amplitude: Med-High
            # Pitch: Med-High
            # Wave: Triangle
            # Notes: Floaty, Happy, Bubbly. A bit loud but in a good way. Oscillate a bit.
            print("Amusement")
        case "anger":
            # Amplitude: High, Unsteady
            # Pitch: Low, Unsteady
            # Wave: Saw
            # Notes: Snappy. Shows annoyance, not rage outburst.
            print("Anger")
        case "caring":
            # Amplitude: Low
            # Pitch: Med, some oscillation to higher
            # Wave: Triangle
            # Notes: Emphasis on softness
            print("Caring")
        case "confusion":
            # Amplitude: Low
            # Pitch: Med-Low -> High closing
            # Wave: Sine
            # Notes: Feels like an uneasy question
            print("Confusion")
        case "curiosity":
            #Amplitude: Med
            #Pitch: Med -> High
            #Wave: Triangle
            #Notes: Like confusion but with eagerness
            print("Curiosity")
        case "fear":
            # Amplitude: Oscillating, unstable
            # Pitch: Med-High
            # Wave: Saw
            # Notes: Shaky, uncertain. Saw highlights panic
            print("Fear")
        case "disgust":
            # Amplitude: Med->Low
            # Pitch: Low->Med->Low
            # Wave: Triangle
            # Notes: Like a kid eating their least favorite vegetable. Ugh. Ew. Short.
            print("Disgust")
        case "joy":
            # Amplitude: High
            # Pitch: Med-High
            # Wave: Square
            # Notes: Unapologetically happy. Loud but pleasant.
            print("Joy")
        case "sadness":
            # Amplitude: Low
            # Pitch: Low
            # Wave: Sine
            # Notes: Soft and under the radar, retreating to silence on tail
            print("Sadness")
        case _:
            # Amplitude: Med
            # Pitch: Med
            # Wave: Sine
            # Notes: Average.
            print("Neutral")