"""Erzeugt public/audio/bestaetigung.wav (eigenes Werk, synthetisch). Ausfuehren: python scripts/make-sound.py"""
import numpy as np, wave
sr=22050
def tone(f,d,a=0.35):
    t=np.linspace(0,d,int(sr*d),False)
    env=np.exp(-t*9)*np.minimum(1,t*200)
    return a*env*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t))
s=np.concatenate([tone(660,0.18),tone(880,0.32)])
w=wave.open('public/audio/bestaetigung.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((s*32767).astype('<i2').tobytes());w.close()
