"""あみ図の森の BGM を作る台本。曲も音も、ぜんぶこの台本の中で作る（外の音源・サンプル・MIDI は使わない）。
   使い方: python3 tools/bgm/make.py [曲の名前…]   要る物: numpy、ffmpeg（libmp3lame）
   出る物: bgm/<名前>.mp3。曲の順番と出る場面は js/bgm.js。差しかえたら js/bgm.js の BGM_V を上げる
   メロディは「音名 長さ(拍)」のならび。r は休み。| で小節を区切り、長さが合わないと止まる"""
import os, subprocess, sys
import numpy as np
SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../bgm')
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
ROOT = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11, 'F#': 6, 'Bb': 10}
KIND = {'': (0, 4, 7), 'm': (0, 3, 7), 'M7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10), '7': (0, 4, 7, 10), '5': (0, 7, 14)}


def midi(s):
    return STEP[s[0]] + s.count('#') - s.count('b') + 12 * (int(s[-1]) + 1)


def chord(s):
    n = 2 if s[1:2] in ('#', 'b') else 1
    return ROOT[s[:n]], KIND[s[n:]]


# ---- 楽器。どれも倍音を足して作る ----
def env(n, a, r):
    e = np.ones(n); a = min(int(a * SR), n); r = min(int(r * SR), n)
    e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[n - r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e


def bars(m, dur, v, parts, tail, soft):
    f = 440 * 2 ** ((m - 69) / 12); n = int(tail * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for ratio, amp, dec in parts:
        if f * ratio < 9000:
            y += amp * np.sin(2 * np.pi * f * ratio * t) * np.exp(-t * dec)
    return y * env(n, soft, .25) * v


def kalimba(m, d, v):
    return bars(m, d, v, [(1, 1, 2.6), (2, .16, 4.5), (3, .05, 7), (5.4, .07 * v, 24)], 2.2, .004) * .9


def musicbox(m, d, v):
    return bars(m, d, v, [(1, 1, 1.7), (2, .22, 2.8), (3.01, .10, 4), (6.2, .05 * v, 14)], 3.0, .003) * .7


def celesta(m, d, v):
    return bars(m, d, v, [(1, 1, 2.2), (2, .10, 4), (4, .22, 5), (8, .03 * v, 12)], 2.6, .003) * .7


def string(m, v, tail, bright, damp, pos):
    f = 440 * 2 ** ((m - 69) / 12); n = int(tail * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k in range(1, 26):
        fk = f * k * np.sqrt(1 + .00006 * k * k)
        if fk > 8000: break
        y += np.sin(np.pi * k * pos) / k ** bright * np.sin(2 * np.pi * fk * t) * np.exp(-t * (damp + .22 * damp * k + fk * .0006))
    return y * env(n, .003, .3) * v


def guitar(m, d, v):
    return string(m, v, 2.6, 1.35, 1.1, .28) * .8


def koto(m, d, v):
    y = string(m, v, 2.8, 1.0, 1.0, .13) * 1.1
    return y


def bass(m, d, v):
    return string(m, v, 1.8, 1.9, 1.5, .4) * 1.0


def flute(m, d, v):
    f = 440 * 2 ** ((m - 69) / 12); n = int((d + .16) * SR); t = np.arange(n) / SR
    vib = 1 + .0035 * np.sin(2 * np.pi * 4.8 * t) * np.clip((t - .25) / .5, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.sin(ph) + .20 * np.sin(2 * ph) + .06 * np.sin(3 * ph)
    b = np.convolve(RNG.standard_normal(n), np.ones(24) / 24, 'same') * .05        # 息の音
    return (y + b) * env(n, .07, .16) * v * .5


def pad(m, d, v):
    f = 440 * 2 ** ((m - 69) / 12); n = int((d + .9) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for det in (-.0022, .0004, .0025):
        p = RNG.random() * 6.28
        for k in range(1, 6):
            y += np.sin(2 * np.pi * f * (1 + det) * k * t + p * k) / k ** 2.1
    return y * env(n, .7, .9) * v * .22


def noise(tail, dec, lo, hi, v):                                                   # 鈴や、木の針の音
    n = int(tail * SR); F = np.fft.rfft(RNG.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log2(np.maximum(q, 1)) - np.log2((lo * hi) ** .5)) / (np.log2(hi / lo) / 2)) ** 2)
    y = np.fft.irfft(F, n); return y / np.abs(y).max() * np.exp(-np.arange(n) / SR * dec) * env(n, .002, .02) * v


def needle(v):                                                                     # 木の針が、かるくふれる音
    n = int(.09 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1650 * t) + .5 * np.sin(2 * np.pi * 2730 * t)) * np.exp(-t * 90) * env(n, .001, .02) * v * .12


def bell(v):
    return noise(.35, 14, 5200, 8200, v) * .10


# ---- 曲 ----
class Song:
    def __init__(s, bpm, beats):
        s.bpm, s.beats, s.ev, s.bar = bpm, beats, [], 0

    def add(s, beat, inst, m, d, v, pan=0, wet=.3):
        s.ev.append((beat, inst, m, d, v, pan, wet))

    def tune(s, at, text, inst, v, pan=0, wet=.35, up=0):
        for i, bar in enumerate(text.split('|')):
            w = bar.split(); p = 0
            for name, d in zip(w[::2], w[1::2]):
                d = float(d)
                if name != 'r':
                    s.add((at + i) * s.beats + p, inst, midi(name) + up, d, v * (1.06 if p == 0 else .94), pan, wet)
                p += d
            if abs(p - s.beats) > 1e-6: raise SystemExit(f'長さが合わない: {bar} = {p}')
        return i + 1

    def back(s, at, chords, style, v=1.0, pads=0.0):
        L = chords.split()
        for i, c in enumerate(L):
            r, K = chord(c); b0 = (at + i) * s.beats; lo = 36 + r + (12 if r < 4 else 0)
            tones = sorted(t for t in ((r + k) % 12 + o for k in K for o in (48, 60)) if 52 <= t <= 69)
            if style == 'waltz':
                s.add(b0, bass, lo, 2, .55 * v, 0, .15)
                for b in (1, 2):
                    for j, t in enumerate(tones[-3:]): s.add(b0 + b + j * .02, guitar, t, 1, .20 * v, -.3, .3)
            elif style == 'arp3':
                s.add(b0, bass, lo, 3, .40 * v, 0, .2)
                for b, j in enumerate((0, 1, 2, 3, 2, 1)): s.add(b0 + b * .5, guitar, tones[min(j, len(tones) - 1)], 1, (.26 if b == 0 else .19) * v, -.3, .35)
            elif style == 'arp4':
                s.add(b0, bass, lo, 4, .42 * v, 0, .2)
                for b, j in enumerate((0, 1, 2, 3, 2, 1, 2, 1)): s.add(b0 + b * .5, guitar, tones[min(j, len(tones) - 1)], 1, (.27 if b % 4 == 0 else .19) * v, -.3, .35)
            elif style == 'slow4':
                s.add(b0, bass, lo, 4, .40 * v, 0, .2)
                for b, j in ((0, 0), (1, 1), (2, 2), (3, 1)): s.add(b0 + b, guitar, tones[min(j, len(tones) - 1)], 2, .24 * v, -.3, .35)
            elif style == 'koto':
                s.add(b0, bass, lo, 4, .34 * v, 0, .25)
                for b, k in ((0, 0), (.5, 7), (1, 12), (2.5, 7)): s.add(b0 + b, koto, 48 + r + (0 if r > 3 else 12) + k - (12 if r > 8 else 0), 2, .20 * v, -.35, .35)
            if pads:
                for t in tones[-3:]: s.add(b0, pad, t, s.beats, pads, .25, .5)
        return len(L)

    def hits(s, a, b, at, fn, v, pan=.4):
        for i in range(a, b):
            for p in at: s.add(i * s.beats + p, lambda m, d, q, f=fn: f(q), 0, 0, v, pan, .25)

    def render(s, end, slow):
        """end=さいごの小節、slow=ゆっくりになる小節の数"""
        total = end * s.beats; g = np.linspace(0, total + 8, 4000); rate = np.ones_like(g)
        k = g > total - slow * s.beats; rate[k] = 1 + .45 * np.clip((g[k] - (total - slow * s.beats)) / (slow * s.beats), 0, 1) ** 1.5
        T = np.concatenate([[0], np.cumsum((rate[1:] + rate[:-1]) / 2 * np.diff(g))]) * 60 / s.bpm
        at = lambda b: np.interp(b, g, T)
        n = int((at(total) + 4.5) * SR); dry = np.zeros((2, n)); wet = np.zeros((2, n))
        for beat, inst, m, d, v, pan, w in sorted(s.ev, key=lambda e: e[0]):
            y = inst(m, (at(beat + d) - at(beat)), v * RNG.uniform(.9, 1.08))
            i = max(0, int((at(beat) + .05 + RNG.normal(0, .006)) * SR)); y = y[:n - i]; a = (pan + 1) * np.pi / 4
            for ch, q in ((0, np.cos(a)), (1, np.sin(a))):
                dry[ch, i:i + len(y)] += y * q; wet[ch, i:i + len(y)] += y * q * w
        # ひびき: 木の小屋くらいの、短くてやわらかい残響
        r = int(1.9 * SR); t = np.arange(r) / SR; out = dry; N = 1 << int(np.ceil(np.log2(n + r)))
        for ch in (0, 1):
            ir = np.convolve(RNG.standard_normal(r), np.ones(9) / 9, 'same') * np.exp(-t * 3.4) * np.clip(t / .018, 0, 1); ir /= np.sqrt((ir ** 2).sum())
            out[ch] += np.fft.irfft(np.fft.rfft(wet[ch], N) * np.fft.rfft(ir, N), N)[:n] * .8
        # 低すぎる音と、耳にささる高い音を、なだらかにへらす
        q = np.fft.rfftfreq(N, 1 / SR); eq = (q / 45) ** 4 / (1 + (q / 45) ** 4) / np.sqrt(1 + (q / 6500) ** 4)
        out = np.stack([np.fft.irfft(np.fft.rfft(c, N) * eq, N)[:n] for c in out])
        f = int(2.5 * SR); out[:, -f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
        return out / np.abs(out).max() * .8


def sanpo():
    """もりのさんぽ。ひるの部屋。ト長調のワルツ"""
    s = Song(112, 3)
    A = 'G Em C D G Em Am D C D Bm Em Am D G G'; B = 'CM7 D Bm Em Am D G G7 C C G Em Am D G D'
    a = ('B4 1 D5 1 G5 1|G5 1.5 F#5 .5 E5 1|E5 1 G5 1 E5 1|D5 2 r 1|B4 1 D5 1 G5 1|B5 1.5 A5 .5 G5 1|A5 1 E5 1 C5 1|D5 3|'
         'E5 1 G5 1 C6 1|B5 .5 A5 1.5 F#5 1|D5 1 F#5 1 B5 1|A5 .5 G5 1.5 E5 1|C5 1 E5 1 A5 1|F#5 1 E5 1 F#5 1|G5 3|r 3')
    b = ('E5 2 G5 1|F#5 2 A5 1|B5 2 F#5 1|G5 3|C6 1.5 B5 .5 A5 1|A5 1 G5 1 F#5 1|B5 2 G5 1|D5 1 F5 1 G5 1|'
         'E5 2 C6 1|C6 1.5 B5 .5 G5 1|D5 1 G5 1 B5 1|B5 1.5 A5 .5 G5 1|A5 2 E5 1|F#5 1 G5 1 A5 1|G5 3|r 1 D5 1 F#5 1')
    p = s.back(0, 'G Em C D', 'arp3')
    s.tune(p, a, kalimba, .62, .15); p += s.back(p, A, 'waltz')
    s.tune(p, a, flute, .36, .2, .45); s.tune(p, a, kalimba, .26, .15); p += s.back(p, A, 'waltz', 1, .05)
    s.tune(p, b, flute, .40, .2, .45); p += s.back(p, B, 'arp3', 1, .09)
    s.tune(p, a, kalimba, .62, .15); p += s.back(p, A, 'waltz', 1, .05)
    s.tune(p, 'B5 1 G5 1 D5 1|E5 1 G5 1 C6 1|B5 1 A5 1 F#5 1|G5 3', kalimba, .5, .15); p += s.back(p, 'G C D G', 'arp3', .9, .06)
    return s.render(p, 3)


def hitome():
    """ひと目ずつ。編むモードとレッスン。音を少なく、ゆっくり。針がふれる音を、とても小さく"""
    s = Song(74, 4); A = 'CM7 Am7 FM7 G Em7 Am7 FM7 G'; B = 'F G Em Am Dm7 G CM7 C'
    a = 'E5 2 G5 1 D5 1|C5 3 r 1|A4 1 C5 1 E5 2|D5 3 r 1|G5 2 E5 1 B4 1|C5 2 E5 2|A5 1.5 G5 .5 E5 1 C5 1|D5 4'
    b = 'A5 2 C6 1 A5 1|B5 1 A5 1 G5 2|G5 2 E5 1 G5 1|E5 3 r 1|F5 2 A5 1 F5 1|D5 1 G5 1 B4 2|C5 4|r 4'
    p = s.back(0, 'CM7 FM7 CM7 G', 'slow4', 1, .06)
    s.tune(p, a, kalimba, .52, .15, .45); p += s.back(p, A, 'slow4', 1, .07)
    s.tune(p, a, kalimba, .50, .15, .45); p += s.back(p, A, 'arp4', .9, .07)
    s.tune(p, b, flute, .28, .2, .5); s.tune(p, b, kalimba, .24, .1, .45); p += s.back(p, B, 'arp4', .9, .08)
    s.tune(p, a, kalimba, .50, .15, .45); p += s.back(p, A, 'slow4', 1, .07)
    s.tune(p, 'E5 2 G5 2|A5 2 C5 2|D5 2 B4 2|C5 4', kalimba, .42, .15, .45); p += s.back(p, 'CM7 FM7 G CM7', 'slow4', .9, .07)
    s.hits(4, p - 4, (1, 3), needle, .5); s.hits(4, p - 4, (1.5,), needle, .3, .5)
    return s.render(p, 2)


def hoshi():
    """ほしの毛糸。よるの部屋。オルゴールの子もり歌"""
    s = Song(84, 3); A = 'F Dm Bb C F Dm Gm C Bb C Am Dm Gm C F F'; B = 'Bb Bbm F Dm Gm C F F7 Bb Bbm F Dm Gm C F F'
    a = ('A5 2 C6 1|A5 2 F5 1|D5 1 F5 1 Bb5 1|G5 3|A5 2 C6 1|D6 2 A5 1|Bb5 1 A5 1 G5 1|E5 3|'
         'D5 1 F5 1 Bb5 1|C6 2 G5 1|A5 1 C6 1 E5 1|F5 3|G5 1 Bb5 1 D6 1|C6 1 Bb5 1 E5 1|F5 3|r 3')
    b = ('D6 2 Bb5 1|Db6 2 Bb5 1|C6 2 A5 1|F5 3|G5 1 A5 1 Bb5 1|E5 2 G5 1|A5 3|C5 1 Eb5 1 F5 1|'
         'D5 1 F5 1 Bb5 1|Db5 1 F5 1 Bb5 1|C6 1.5 Bb5 .5 A5 1|A5 1 F5 1 D5 1|Bb5 2 G5 1|G5 1 F5 1 E5 1|F5 3|r 3')
    p = s.back(0, 'F Bb F C', 'arp3', .8, .06)
    s.tune(p, a, musicbox, .46, .1, .5); p += s.back(p, A, 'arp3', .8, .07)
    s.tune(p, b, musicbox, .42, .1, .5); p += s.back(p, B, 'arp3', .8, .10)
    s.tune(p, a, musicbox, .44, .1, .5); p += s.back(p, A, 'arp3', .75, .07)
    s.tune(p, 'C6 1 A5 1 F5 1|D5 1 F5 1 Bb5 1|G5 1 E5 1 C5 1|F5 3', musicbox, .36, .1, .5); p += s.back(p, 'F Bb C F', 'arp3', .7, .07)
    return s.render(p, 3)


def tree():
    """ツリーのあかり。クリスマスの2日間。チェレスタと小さな鈴"""
    s = Song(100, 4); A = 'D F#m G A Bm G A D'; B = 'G A F#m Bm Em A D D7'
    a = 'F#5 1 A5 1 D6 1 A5 1|C#6 1.5 A5 .5 F#5 2|G5 1 B5 1 D6 1 B5 1|A5 3 r 1|D6 1 C#6 1 B5 1 F#5 1|G5 1.5 A5 .5 B5 2|A5 1 F#5 1 E5 1 C#5 1|D5 3 r 1'
    b = 'B5 2 D6 2|C#6 1 B5 1 A5 2|A5 2 C#6 1 A5 1|B5 3 r 1|G5 1 A5 1 B5 1 G5 1|A5 1 G5 1 E5 2|F#5 2 A5 2|D6 3 r 1'
    p = s.back(0, 'D G D A', 'arp4', .9, .05)
    s.tune(p, a, celesta, .50, .15, .45); p += s.back(p, A, 'arp4', 1, .05)
    s.tune(p, a, celesta, .46, .15, .45); s.tune(p, a, flute, .22, .25, .5); p += s.back(p, A, 'arp4', 1, .07)
    s.tune(p, b, flute, .32, .2, .5); s.tune(p, b, celesta, .26, .1, .45); p += s.back(p, B, 'arp4', 1, .10)
    s.tune(p, a, celesta, .50, .15, .45); s.tune(p, a, celesta, .14, -.2, .5, 12); p += s.back(p, A, 'arp4', 1, .08)
    s.tune(p, 'A5 1 F#5 1 D5 2|B5 1 G5 1 D5 2|A5 1 E5 1 C#5 2|D5 4', celesta, .42, .15, .45); p += s.back(p, 'D G A D', 'arp4', .9, .07)
    s.hits(2, p - 2, (0, 1, 2, 3), bell, .5); s.hits(12, p - 4, (.5, 1.5, 2.5, 3.5), bell, .22, .5)
    return s.render(p, 2)


def hatsuhi():
    """はつひので。年こしとお正月。ことのような音と笛、5つの音のメロディ"""
    s = Song(88, 4); A = 'G Em C D G Em D G'; B = 'C D Em Em C D G G'
    a = 'D5 1 G5 1 A5 1 B5 1|B5 1.5 A5 .5 G5 2|E5 1 G5 1 A5 1 G5 1|D5 3 r 1|B5 1 D6 1 B5 1 A5 1|G5 1 A5 1 E5 2|D5 1 E5 1 A5 2|G5 3 r 1'
    b = 'E6 2 D6 1 B5 1|A5 2 D6 2|B5 1 A5 1 G5 1 E5 1|E5 3 r 1|G5 1 A5 1 G5 1 E5 1|D5 1 E5 1 A5 2|B5 1 A5 1 G5 2|G5 3 r 1'
    p = s.back(0, 'G C G D', 'koto', 1, .05)
    s.tune(p, a, koto, .46, .15, .4); p += s.back(p, A, 'koto', 1, .05)
    s.tune(p, a, koto, .40, .15, .4); s.tune(p, a, flute, .24, .25, .5); p += s.back(p, A, 'koto', 1, .07)
    s.tune(p, b, flute, .34, .2, .5); p += s.back(p, B, 'koto', 1.1, .09)
    s.tune(p, a, koto, .46, .15, .4); p += s.back(p, A, 'koto', 1, .07)
    s.tune(p, 'B5 1 A5 1 G5 2|E5 1 G5 1 A5 2|D5 1 E5 1 A5 2|G5 4', koto, .42, .15, .4); p += s.back(p, 'G C D G', 'koto', .9, .07)
    s.hits(4, p - 3, (0,), bell, .6)
    return s.render(p, 2)


SONGS = dict(sanpo=sanpo, hitome=hitome, hoshi=hoshi, tree=tree, hatsuhi=hatsuhi)
os.makedirs(OUT, exist_ok=True)
for name in sys.argv[1:] or SONGS:
    RNG = np.random.default_rng(7); y = SONGS[name]()
    raw = (y.T * 32767).astype('<i2').tobytes()
    # 曲ごとの大きさを、-20 LUFS にそろえる
    r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=raw, capture_output=True)
    lufs = float(r.stderr.decode().rsplit('I:', 1)[1].split()[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', f'volume={-20 - lufs}dB,alimiter=limit=0.8:level=0', '-c:a', 'libmp3lame', '-b:a', '80k',
                    '-metadata', f'title={SONGS[name].__doc__.split("。")[0]}', '-metadata', 'artist=あみ図の森', os.path.join(OUT, name + '.mp3')], input=raw, check=True)
    print(name, f'{y.shape[1] / SR:.1f}秒', f'{lufs:.1f} LUFS →', os.path.getsize(os.path.join(OUT, name + '.mp3')) // 1024, 'KB')
