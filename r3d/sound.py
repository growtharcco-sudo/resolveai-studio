"""Music and sound effects made in code (free, no licences). Everything is a function of the timeline."""
import numpy as np, subprocess
SR = 48000
rng = np.random.default_rng(7)


def env(n, a=.005, d=.3): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, fc):                                                          # gentle one-pole, twice
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, np.clip(fc / (SR / 2), 1e-4, .99), output="sos"), x)
def hp(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, fc / (SR / 2), "high", output="sos"), x)


class Mix:
    def __init__(s, T): s.n = int(T * SR) + 1; s.a = np.zeros((s.n + SR * 4, 2)); s.wet = np.zeros_like(s.a)
    def add(s, x, t, g=1., pan=0., wet=0.):
        i = int(t * SR); x = x if i >= 0 else x[-i:]; i = max(i, 0); x = x[:max(0, len(s.a) - i)]
        st = np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.414 * g; s.a[i:i + len(x)] += st; s.wet[i:i + len(x)] += st * wet
    def out(s):
        from scipy.signal import fftconvolve
        k = int(2.4 * SR); ir = rng.standard_normal((k, 2)) * np.exp(-np.arange(k) / SR / .55)[:, None]; ir = np.stack([lp(ir[:, c], 5200) for c in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0))
        w = np.stack([fftconvolve(s.wet[:, c], ir[:, c])[:len(s.a)] for c in (0, 1)], 1); return (s.a + w * .8)[:s.n]


def thud(f=62, d=.22, click=.5): n = int(.8 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (f * t + 26 * .03 * (1 - np.exp(-t / .03)))) * env(n, .002, d) + click * lp(rng.standard_normal(n), 2600) * env(n, .001, .022)
def paper(d=.05): n = int(.3 * SR); return hp(lp(rng.standard_normal(n), 7000), 900) * env(n, .001, d)
def boom(): n = int(3 * SR); t = np.arange(n) / SR; return np.tanh(2.2 * np.sin(2 * np.pi * (38 * t + 60 * .09 * (1 - np.exp(-t / .09)))) * env(n, .003, .9)) + .35 * lp(rng.standard_normal(n), 900) * env(n, .002, .25)
def whoosh(d=.5, up=True):
    n = int(d * SR); x = rng.standard_normal(n); t = np.linspace(0, 1, n); y = np.zeros(n); B = 24; e = np.sin(np.pi * t ** 1.6) ** 2
    for b in range(B):                                                  # moving band by crossfading fixed bands
        c = 300 * (18 ** (b / (B - 1))); pos = (t if up else 1 - t) * (B - 1); w = np.exp(-((pos - b) / 1.6) ** 2)
        if w.max() > .01: y += (lp(x, c * 1.25) - lp(x, c * .8)) * w
    return y * e * 3
def riser(d, f0=70, f1=420): n = int(d * SR); t = np.arange(n) / SR; k = t / d; ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (k ** 1.6)) / SR; return lp((np.sin(ph) + .5 * np.sin(2.01 * ph) + .3 * np.sin(3.02 * ph)), 2400) * k ** 2
def pluck(f, d=.35): n = int(1.2 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + .45 * np.sin(4 * np.pi * f * t) * np.exp(-t / .08) + .2 * np.sin(6 * np.pi * f * t) * np.exp(-t / .04)) * env(n, .004, d)
def pad(fs, d):
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f in fs:
        for q in (-.35, 0, .4): y += ((f * (1 + q / 100)) * t + rng.random()) % 1 * 2 - 1
    y = lp(y / len(fs) / 3, 900); a = int(min(.5, d / 3) * SR); y[:a] *= np.linspace(0, 1, a); y[-a:] *= np.linspace(1, 0, a); return y
def tick(f=2400): n = int(.05 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + .5 * rng.standard_normal(n)) * np.exp(-t / .006)
def ding(f=1318): n = int(2 * SR); t = np.arange(n) / SR; return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, a, d in ((1, 1, .7), (2.76, .35, .3), (5.4, .15, .12)))
def hz(m): return 440 * 2 ** ((m - 69) / 12)


def master(mix, voice, out, gain=.5):
    """Duck the music under the narrator, then loudness for Reels (about -14 LUFS)."""
    import soundfile as sf
    m = mix.out(); m = m / max(1e-6, np.abs(m).max()) * .8; n = len(m); pad = 4 * SR; raw, vo, tmp = (out[:-4] + e for e in (".bed.wav", ".vo.wav", ".long.wav"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-ar", str(SR), "-ac", "1", vo], check=True); v, _ = sf.read(vo); v = np.pad(v, (0, max(0, n + pad - len(v))))[:n + pad]
    sf.write(vo, np.stack([v, v], 1), SR); sf.write(raw, np.pad(m, ((0, pad), (0, 0)) if m.ndim == 2 else (0, pad)), SR)   # both sides padded: ffmpeg may drop the last second otherwise
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-i", vo, "-filter_complex",
        f"[1:a]aformat=channel_layouts=stereo,asplit=2[v][k];[0:a]volume={gain}[b];[b][k]sidechaincompress=threshold=0.03:ratio=3.2:attack=12:release=240[d];[d][v]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=9,aresample={SR}[o]",
        "-map", "[o]", "-c:a", "pcm_s16le", tmp], check=True)
    w, _ = sf.read(tmp); assert len(w) >= n, f"sound too short: {len(w) / SR:.2f} of {n / SR:.2f} s"; sf.write(out, w[:n], SR, subtype="PCM_16")
