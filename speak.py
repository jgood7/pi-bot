import numpy as np
import sounddevice as sd

def generate_harmonized_wave(frequency, duration, sample_rate=44100):

    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

    # Root frequency
    root = np.sin(2 * np.pi * frequency * t)

    # First harmonic
    third = np.sin(2 * np.pi * frequency * (5/4) * t)

    # Second harmonic
    fifth = np.sin(2 * np.pi * frequency * (3/2) * t)

    # Combine and normalize
    waveform = (root + third + fifth) / 3
    waveform *= 0.5  # Lower volume to prevent clipping

    # Apply quick fade in/out
    fade_len = int(sample_rate * 0.01)  # 10ms fade
    fade = np.linspace(0, 1, fade_len)
    waveform[:fade_len] *= fade
    waveform[-fade_len:] *= fade[::-1]

    return waveform

pitch = np.array([1,2,1,2,1,10]) #Pitch track

# Number of values to interpolate to
new_length = 50

# Create x positions for original and interpolated arrays
x_pitch = np.linspace(0, 1, len(pitch))
x_pitch_interp = np.linspace(0, 1, new_length)

# Perform linear interpolation
interpolated = np.interp(x_pitch_interp, x_pitch, pitch)

print(interpolated)
sequence=[]
for value in interpolated:
    wave = generate_harmonized_wave(100*value,0.03)
    sequence.append(wave)

with sd.OutputStream(samplerate=44100, channels=1) as stream:
    stream.write(np.concatenate(sequence).astype(np.float32))