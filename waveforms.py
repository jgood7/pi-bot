import numpy as np
import sounddevice as sd

def triangle(frequency, t):
    root = 2*np.abs(2*((frequency*t)%1)-1)-1
    third = 2 * np.abs(2 * ((frequency * t) % 1) - 1)*(5/4) - 1
    fifth = 2 * np.abs(2 * ((frequency * t) % 1) - 1)*(3/2) - 1
    vibrato=0.01*np.sin(2*np.pi*5*t)

    waveform = (root+third+fifth)/3
    waveform= 0.7*waveform+0.3*vibrato
    return waveform


def sine(frequency, t):
    root = np.sin(2 * np.pi*frequency * t)
    third = root*5/4
    fifth = root*3/2
    vibrato = 0.01 * np.sin(2 * np.pi * 5 * t)

    waveform = (root + third + fifth) / 3
    waveform = 0.7 * waveform + 0.3 * vibrato
    return waveform

def saw(frequency,t):
    root = np.array(2*(t*frequency)%1)-1
    third = np.array(2 * (t * frequency) % 1)*(5/4) - 1
    fifth = np.array(2 * (t * frequency) % 1) * (3/2) - 1
    vibrato = 0.01 * np.sin(2 * np.pi * 5 * t)

    waveform = (root + third + fifth) / 3
    waveform = 0.7 * waveform + 0.3 * vibrato
    return waveform

def square(frequency,t):
    root=np.where(np.sin(2 * np.pi * frequency * t) > 0, 1., -1.)
    third=np.where(np.sin(2 * np.pi * frequency * t * (5 / 4)) > 0, 1., -1.)
    fifth=np.where(np.sin(2 * np.pi * frequency * t * (3 / 2)) > 0, 1., -1.)
    vibrato = 0.01 * np.sin(2 * np.pi * 5 * t)

    waveform = (root + third + fifth) / 3
    waveform = 0.7 * waveform + 0.3 * vibrato
    return waveform

def generate_harmonized_wave(frequency,duration,amplitude,wave_type,sample_rate=44100):
    t = np.linspace(0,duration,int(sample_rate*duration),endpoint=False)
    waveform=None
    if wave_type=='sine':
        waveform=sine(frequency,t)
    if wave_type=='saw':
        waveform=saw(frequency,t)
    if wave_type=='square':
        waveform=square(frequency,t)
    if wave_type=='triangle':
        waveform=triangle(frequency,t)
    waveform*=0.5*amplitude

    fade_length=int(sample_rate*0.01) #10ms
    fade = np.linspace(0,1,fade_length)
    waveform[:fade_length]*=fade #in
    waveform[-fade_length:] *= fade[::-1] #out

    return waveform


def speak(pitch,amplitude,duration,wave_type):
    dialogue_length = int(duration / 0.03)
    x_pitch=np.linspace(0,1,len(pitch))
    interpolated_x_pitch=np.linspace(0,1,dialogue_length)

    x_amp=np.linspace(0,1,len(amplitude))
    interpolated_x_amp=np.linspace(0,1,dialogue_length)

    interp_pitch=np.clip(np.interp(interpolated_x_pitch,x_pitch,pitch),0,None)
    interp_amplitude=np.clip(np.interp(interpolated_x_amp,x_amp,amplitude),0,None)

    gap=len(interpolated_x_pitch)//(len(pitch)-1)
    for v in range(len(pitch)):
        if pitch[v]==-1:
            interp_amplitude[v*gap-gap+1:v*gap+1]=0
            if len(pitch)>v+1:
                interp_amplitude[v * gap + 1:v * gap + 1+gap] = pitch[v+1]
    sequence=[]
    for value in range(len(interpolated_x_pitch)):
        wave=generate_harmonized_wave(200*interp_pitch[value],0.03,float(interp_amplitude[value]),wave_type)
        sequence.append(wave)
    with sd.OutputStream(samplerate=44100, channels=1) as stream:
        stream.write(np.concatenate(sequence).astype(np.float32))

'''
pitch = np.array([1,10,1,10,-1,1,10,-1])
amplitude=np.array([1,1,1])
dialogue_length=2 #seconds

for w in ['triangle','sine','square','saw']:
    speak(pitch,amplitude,dialogue_length,w)
'''