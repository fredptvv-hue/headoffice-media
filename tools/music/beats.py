"""Original royalty free backing beats. Run: python3 beats.py  -> afro.wav, house.wav, hiphop.wav (60s each)."""
import numpy as np, wave
SR = 44100
rng = np.random.default_rng(7)

def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-t / d)

def kick(dur=0.35, f0=110, f1=45):
    n = int(SR * dur); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)

def snare(dur=0.2):
    n = int(SR * dur); t = np.arange(n) / SR
    return (rng.normal(0, 1, n) * 0.6 + np.sin(2 * np.pi * 190 * t) * 0.5) * env(n, 0.001, 0.06)

def clap(dur=0.25):
    n = int(SR * dur); x = rng.normal(0, 1, n)
    e = np.zeros(n)
    for o in (0, 0.01, 0.02):
        s = int(o * SR); e[s:] += env(n - s, 0.0005, 0.05)
    return x * e * 0.5

def hat(dur=0.05, open_=False):
    n = int(SR * (0.25 if open_ else dur)); x = rng.normal(0, 1, n)
    x = np.diff(np.concatenate([[0], x]))  # brighten
    return x * env(n, 0.0005, 0.08 if open_ else 0.015) * 0.25

def shaker(dur=0.08):
    n = int(SR * dur); x = rng.normal(0, 1, n)
    return np.diff(np.concatenate([[0], x])) * env(n, 0.01, 0.025) * 0.18

def logdrum(freq, dur=0.4):
    n = int(SR * dur); t = np.arange(n) / SR
    f = freq * (1 + 0.6 * np.exp(-t * 25))
    return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(n, 0.002, 0.18) * 0.55

def bass(freq, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)) * env(n, 0.005, dur * 0.6) * 0.45

def chord(freqs, dur, bright=0.3):
    n = int(SR * dur); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) + bright * np.sin(6 * np.pi * f * t) / 3 for f in freqs)
    return s / len(freqs) * env(n, 0.01, dur * 0.5) * 0.35

def place(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[: j - i]

def note(m): return 440 * 2 ** ((m - 69) / 12)

def build(bpm, bars, pattern):
    beat = 60 / bpm; L = bars * 4 * beat
    buf = np.zeros(int(SR * (L + 1)))
    for b in range(bars):
        pattern(buf, b, b * 4 * beat, beat)
    return buf[: int(SR * L)]

# Afrobeats: ~104 bpm, syncopated kick, rim/clap on 3, shakers, log drum and warm chords
PROG_A = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]
def afro(buf, b, t0, q):
    s = q / 4
    for k in (0, 3, 6, 10, 14): place(buf, kick() * 0.9, t0 + k * s * 1)
    for k in (8, 11): place(buf, clap(), t0 + k * s)
    for k in range(16): place(buf, shaker(), t0 + k * s)
    root = PROG_A[b % 4][0] - 24
    for k, m in ((0, 0), (3, 0), (6, 7), (10, 5), (12, 7)): place(buf, logdrum(note(root + m)), t0 + k * s)
    place(buf, chord([note(m) for m in PROG_A[b % 4]], 4 * q, 0.2), t0)

# House: 124 bpm four on the floor, offbeat open hats, clap on 2 and 4, stab chords
PROG_H = [[57, 60, 64, 67], [53, 57, 60, 64], [50, 53, 57, 60], [55, 59, 62, 65]]
def house(buf, b, t0, q):
    for k in range(4): place(buf, kick(0.3, 130, 50), t0 + k * q)
    for k in (1, 3): place(buf, clap(), t0 + k * q)
    for k in range(4): place(buf, hat(open_=True), t0 + k * q + q / 2)
    for k in range(8): place(buf, hat(), t0 + k * q / 2)
    for k in (0.5, 1.5, 2.75, 3.5): place(buf, chord([note(m) for m in PROG_H[b % 4]], q * 0.4, 0.5), t0 + k * q)
    root = PROG_H[b % 4][0] - 24
    for k in range(4): place(buf, bass(note(root), q * 0.45), t0 + k * q + q / 2)

# Hip hop: 88 bpm, boom bap kick and snare, swung hats, mellow keys and sub bass
PROG_R = [[57, 60, 64, 67], [55, 59, 62, 65], [53, 57, 60, 64], [52, 55, 59, 62]]
def hiphop(buf, b, t0, q):
    for k in (0, 1.75, 2.5): place(buf, kick(0.4, 100, 42), t0 + k * q)
    for k in (1, 3): place(buf, snare() * 0.8, t0 + k * q)
    for k in range(8):
        sw = 0.06 * q if k % 2 else 0
        place(buf, hat() * (0.8 if k % 2 else 1), t0 + k * q / 2 + sw)
    place(buf, chord([note(m) for m in PROG_R[b % 4]], 4 * q, 0.1), t0)
    root = PROG_R[b % 4][0] - 24
    place(buf, bass(note(root), 1.5 * q), t0); place(buf, bass(note(root), q), t0 + 2.5 * q)

def save(name, x):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.85
    fade = int(SR * 0.05); x[:fade] *= np.linspace(0, 1, fade)
    st = np.stack([x, np.roll(x, 120)], 1)  # light width
    with wave.open(name, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())

if __name__ == '__main__':
    save('afro.wav', build(104, 26, afro))
    save('house.wav', build(124, 31, house))
    save('hiphop.wav', build(88, 22, hiphop))
    print('done')
