#!/usr/bin/env python3
"""compose_score.py — 100% original, copyright-free synthetic score (numpy + scipy only).

這支程式是《培養皿的天邊》用的原創配樂合成腳本：沒有任何取樣庫、沒有第三方音樂，
全部用加法合成 / 噪音 / 脈衝響應殘響算出來，所以不會有版權問題。

Usage:
    pip install numpy scipy
    python3 compose_score.py                       # -> score_raw.wav (60s, 48kHz stereo)
    python3 compose_score.py --out my_score.wav
    # 然後響度標準化 (-14 LUFS) 並合進影片：
    ffmpeg -i score_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 score_norm.wav
    ffmpeg -i film.mp4 -i score_norm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest film_music.mp4

How to adapt it to YOUR film (改成你自己的片子):
    - 時間點寫死在 build_score() 裡（例如 22.55 秒是撞上玻璃牆的瞬間）。
      先把你影片每個重要事件的秒數記下來，再把音符/重音搬到那些秒數。
    - 樂器函式：celesta / piano / harp / strings pad / cello drone / wind / glass stinger。
    - 想改長度：改 DURATION，並同步調整 build_score() 裡的時間點。
"""
from __future__ import annotations

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DURATION = 60.0
N = int(SR * DURATION)
RNG = np.random.default_rng(42)

_NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def hz(s: str) -> float:
    s = s.strip()
    acc = 0
    if len(s) > 1 and s[1] in "#b":
        acc = 1 if s[1] == "#" else -1
        letter, octv = s[0], int(s[2:])
    else:
        letter, octv = s[0], int(s[1:])
    midi = 12 * (octv + 1) + _NOTE[letter] + acc
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def eq_power_pan(pan: float):
    """pan -1 left, +1 right."""
    a = (pan + 1.0) * 0.5 * (np.pi / 2.0)
    return np.cos(a), np.sin(a)


def add_mono(buf: np.ndarray, sig: np.ndarray, t0: float, pan: float = 0.0, gain: float = 1.0):
    i0 = int(round(t0 * SR))
    if i0 >= buf.shape[0] or i0 + 1 < 0:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    n = min(len(sig), buf.shape[0] - i0)
    if n <= 0:
        return
    l, r = eq_power_pan(pan)
    buf[i0 : i0 + n, 0] += sig[:n] * l * gain
    buf[i0 : i0 + n, 1] += sig[:n] * r * gain


def add_stereo(buf: np.ndarray, sig: np.ndarray, t0: float, gain: float = 1.0):
    i0 = int(round(t0 * SR))
    if i0 >= buf.shape[0]:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    n = min(sig.shape[0], buf.shape[0] - i0)
    if n <= 0:
        return
    buf[i0 : i0 + n] += sig[:n] * gain


def cosine_attack_release(n: int, attack: float, release: float, sr: int = SR) -> np.ndarray:
    env = np.ones(n, dtype=np.float64)
    na = min(max(int(attack * sr), 1), n)
    nr = min(max(int(release * sr), 1), n)
    env[:na] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, na))
    env[-nr:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, nr))
    return env


def exp_decay(t: np.ndarray, tau: float) -> np.ndarray:
    return np.exp(-t / max(tau, 1e-4))


# ---------------------------------------------------------------------------
# Instruments
# ---------------------------------------------------------------------------

def celesta(freq: float, dur: float, vel: float = 0.7) -> np.ndarray:
    """Bell-like celesta / music-box partials."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    # Slight inharmonicity, strong even/odd mix, bright but short highs
    partials = [1.0, 2.0, 2.76, 4.07, 5.43, 6.75, 8.21, 10.05]
    amps = [1.00, 0.42, 0.55, 0.22, 0.16, 0.09, 0.06, 0.035]
    taus = [2.20, 1.35, 1.05, 0.70, 0.48, 0.32, 0.22, 0.15]
    # Stretch decay a little for lower notes
    stretch = (260.0 / max(freq, 80.0)) ** 0.25
    sig = np.zeros(n, dtype=np.float64)
    for p, a, tau in zip(partials, amps, taus):
        f = freq * p
        if f >= SR * 0.48:
            continue
        # tiny detune for shimmer
        f2 = f * 1.0015
        sig += a * np.sin(2 * np.pi * f * t) * exp_decay(t, tau * stretch)
        sig += a * 0.22 * np.sin(2 * np.pi * f2 * t) * exp_decay(t, tau * stretch * 0.85)
    att = min(int(0.0035 * SR), n)
    env = np.ones(n)
    env[:att] = np.linspace(0.0, 1.0, att)
    # Soft hammer tick
    tick = RNG.normal(0, 1, n) * np.exp(-t / 0.007) * 0.025
    out = (sig * env + tick) * (0.22 * vel)
    return out


def piano(freq: float, dur: float, vel: float = 0.7) -> np.ndarray:
    """Additive piano with inharmonicity and hammer noise."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    B = 0.00028
    npart = 20 if freq < 300 else (14 if freq < 700 else 10)
    sig = np.zeros(n, dtype=np.float64)
    base_tau = 3.4 * (180.0 / max(freq, 60.0)) ** 0.45
    for k in range(1, npart + 1):
        fk = freq * k * np.sqrt(1.0 + B * k * k)
        if fk >= SR * 0.48:
            break
        tau = base_tau / (k ** 0.68)
        amp_k = (1.0 / (k ** 1.12)) * (1.0 if k < 8 else 0.7)
        # slight two-string beating on mid partials
        beat = 1.0 + (0.00035 if 2 <= k <= 8 else 0.0)
        sig += amp_k * np.sin(2 * np.pi * fk * t) * exp_decay(t, tau)
        if beat != 1.0:
            sig += amp_k * 0.45 * np.sin(2 * np.pi * fk * beat * t) * exp_decay(t, tau * 0.9)
    att = min(int(0.0028 * SR), n)
    env = np.ones(n)
    env[:att] = np.linspace(0.0, 1.0, att)
    hammer = RNG.normal(0, 1, n) * np.exp(-t / 0.011) * 0.035 * vel
    # Mild lowpass feel on hammer: one-pole
    a = 0.15
    for i in range(1, n):
        hammer[i] = a * hammer[i] + (1 - a) * hammer[i - 1] if i < 40 else hammer[i]
        break  # don't actually loop the whole hammer; keep raw (short)
    out = (sig * env + hammer) * (0.20 * vel)
    return out


def harp(freq: float, dur: float, vel: float = 0.6) -> np.ndarray:
    """Short plucked harmonic pluck (harp / psaltery)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.zeros(n, dtype=np.float64)
    for k, (a, tau) in enumerate([(1, 1.1), (0.45, 0.7), (0.28, 0.45), (0.14, 0.28), (0.08, 0.18)], start=1):
        f = freq * k
        if f >= SR * 0.48:
            break
        sig += a * np.sin(2 * np.pi * f * t) * exp_decay(t, tau)
    att = min(int(0.002 * SR), n)
    env = np.ones(n)
    env[:att] = np.linspace(0.0, 1.0, att)
    return sig * env * (0.16 * vel)


def pad_chord(freqs: list[float], dur: float, amp: float = 0.1,
              attack: float = 1.2, release: float = 2.0,
              brightness: float = 1.0, vibrato: float = 0.35) -> np.ndarray:
    """Stereo string/choir pad. Returns (n, 2)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)
    cents_l = [-12, -5, -1, 4]
    cents_r = [-8, -2, 3, 10]
    for f in freqs:
        for side, cents, dest in ((-1, cents_l, left), (1, cents_r, right)):
            for vi, c in enumerate(cents):
                det = 2.0 ** (c / 1200.0)
                ff = f * det
                ph = RNG.uniform(0, 2 * np.pi)
                lfo = vibrato * 0.015 * np.sin(2 * np.pi * (0.55 + 0.13 * vi) * t + ph)
                hmax = min(int(12 * brightness), int(0.45 * SR / max(ff, 1)))
                hmax = max(hmax, 2)
                tone = np.zeros(n, dtype=np.float64)
                for h in range(1, hmax + 1):
                    # warmer rolloff; odd harmonics slightly stronger
                    w = (1.0 / (h ** (1.05 + 0.15 * (1.2 - brightness))))
                    if h % 2 == 0:
                        w *= 0.78
                    tone += w * np.sin(2 * np.pi * ff * h * t + ph + lfo * h * 0.3)
                dest += tone
    # normalize by voice count roughly
    scale = amp / max(len(freqs) * 3.2, 1e-6)
    left *= scale
    right *= scale
    env = cosine_attack_release(n, attack, release)
    # very slow amplitude breath
    breath = 1.0 + 0.04 * np.sin(2 * np.pi * 0.09 * t)
    left *= env * breath
    right *= env * breath
    return np.stack([left, right], axis=1)


def cello_drone(freq: float, dur: float, amp: float = 0.12,
                attack: float = 1.5, release: float = 2.0) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    vib = 0.012 * np.sin(2 * np.pi * 0.7 * t)
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t + vib)
        + 0.45 * np.sin(2 * np.pi * freq * 2 * t + 0.3)
        + 0.18 * np.sin(2 * np.pi * freq * 3 * t)
        + 0.08 * np.sin(2 * np.pi * freq * 4 * t)
    )
    # light bow noise
    noise = RNG.normal(0, 1, n)
    # one-pole lowpass
    alpha = 0.02
    for i in range(1, min(n, 8)):  # don't python-loop all; just mix a little raw
        pass
    # cheap noise color via difference
    bow = (noise - np.concatenate(([0], noise[:-1]))) * 0.02 * np.sin(2 * np.pi * freq * t)
    env = cosine_attack_release(n, attack, release)
    sig = (sig + bow) * env * amp
    # slight stereo
    out = np.zeros((n, 2))
    out[:, 0] = sig * 0.95
    out[:, 1] = sig * 1.05
    return out


def pink_noise(n: int) -> np.ndarray:
    x = RNG.normal(0, 1, n)
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1.0 / SR)
    f[0] = 1.0
    spec = spec / np.sqrt(f)
    spec[0] = 0
    y = np.fft.irfft(spec, n)
    y /= np.max(np.abs(y)) + 1e-12
    return y


def bandpass(x: np.ndarray, lo: float, hi: float, order: int = 3) -> np.ndarray:
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x)


def wind_layer(dur: float, lo: float, hi: float, amp: float,
               attack: float, release: float, lfo_hz: float = 0.25) -> np.ndarray:
    """Stereo wind / breeze. Returns (n, 2)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    # Independent pink for L/R, then bandpass
    l = bandpass(pink_noise(n), lo, hi)
    r = bandpass(pink_noise(n), lo * 1.05, hi * 0.97)
    env = cosine_attack_release(n, attack, release)
    gust = 1.0 + 0.35 * np.sin(2 * np.pi * lfo_hz * t + 0.4)
    gust *= 1.0 + 0.18 * np.sin(2 * np.pi * (lfo_hz * 2.3) * t)
    l = l * env * gust * amp
    r = r * env * gust * amp * 0.96
    return np.stack([l, r], axis=1)


def glass_stinger() -> np.ndarray:
    """Modal glass impact + low thud. Stereo, ~2.8s."""
    dur = 2.8
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    # Modal frequencies loosely inspired by struck glass / wine-glass plus dish
    modes = [
        (78.0, 0.55, 0.18),
        (186.0, 0.40, 0.28),
        (1180.0, 0.85, 0.55),
        (2470.0, 1.00, 0.42),
        (3920.0, 0.70, 0.28),
        (5610.0, 0.48, 0.16),
        (7840.0, 0.32, 0.10),
        (10150.0, 0.18, 0.07),
    ]
    sig_l = np.zeros(n)
    sig_r = np.zeros(n)
    for f, a, tau in modes:
        ph = RNG.uniform(0, 2 * np.pi)
        tone = a * np.sin(2 * np.pi * f * t + ph) * exp_decay(t, tau)
        tone += a * 0.25 * np.sin(2 * np.pi * f * 1.0024 * t + ph) * exp_decay(t, tau * 0.8)
        # slightly different L/R decay for width
        sig_l += tone
        sig_r += a * np.sin(2 * np.pi * f * 1.001 * t + ph + 0.2) * exp_decay(t, tau * 1.04)
    # Impact noise burst (high)
    burst = pink_noise(n)
    burst = bandpass(burst, 800, 12000, order=2)
    burst *= np.exp(-t / 0.028) * 0.7
    # Low thud
    thud = np.sin(2 * np.pi * 58 * t) * np.exp(-t / 0.11) * 0.7
    thud += np.sin(2 * np.pi * 92 * t) * np.exp(-t / 0.07) * 0.25
    att = min(int(0.0012 * SR), n)
    ramp = np.ones(n)
    ramp[:att] = np.linspace(0.0, 1.0, att)
    left = (sig_l + burst + thud) * ramp
    right = (sig_r + burst * 0.9 + thud) * ramp
    peak = max(np.max(np.abs(left)), np.max(np.abs(right)), 1e-9)
    scale = 0.72 / peak
    return np.stack([left, right], axis=1) * scale


def heartbeat(dur: float, bpm: float, amp: float) -> np.ndarray:
    """Very soft low pulse (not literal anatomy, just tension ostinato)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    period = 60.0 / bpm
    sig = np.zeros(n)
    t0 = 0.0
    while t0 < dur:
        i = int(t0 * SR)
        m = int(0.18 * SR)
        if i >= n:
            break
        tt = np.arange(min(m, n - i)) / SR
        pulse = np.sin(2 * np.pi * 52 * tt) * np.exp(-tt / 0.045)
        pulse += 0.4 * np.sin(2 * np.pi * 80 * tt) * np.exp(-tt / 0.03)
        sig[i : i + len(pulse)] += pulse
        t0 += period
    env = cosine_attack_release(n, 1.2, 1.6)
    sig *= env * amp
    out = np.zeros((n, 2))
    out[:, 0] = sig
    out[:, 1] = sig
    return out


def high_air(dur: float, amp: float) -> np.ndarray:
    """Sterile lab air — faint high hiss."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bandpass(pink_noise(n), 2500, 9000, order=2)
    env = cosine_attack_release(n, 2.0, 2.5)
    lfo = 1.0 + 0.12 * np.sin(2 * np.pi * 0.15 * t)
    y = x * env * lfo * amp
    return np.stack([y, bandpass(pink_noise(n), 2600, 8800, 2) * env * lfo * amp * 0.9], axis=1)


# ---------------------------------------------------------------------------
# Reverb (stereo IR convolution)
# ---------------------------------------------------------------------------

def make_ir(rt60: float = 1.85, predelay: float = 0.016, n_sec: float = 3.4, seed: int = 7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(n_sec * SR)
    t = np.arange(n) / SR
    # Late tail: pink-ish noise with exponential and high-frequency damping
    raw = rng.normal(0, 1, n)
    # tilt spectrum slightly dark
    spec = np.fft.rfft(raw)
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = 1
    spec = spec / (f ** 0.35)
    spec[0] = 0
    tail = np.fft.irfft(spec, n)
    # 60 dB decay
    tail *= np.exp(-t * 6.91 / rt60)
    # fade very end
    fade = int(0.15 * SR)
    tail[-fade:] *= np.linspace(1, 0, fade)
    ir = tail * 0.35
    # Early reflections
    er = [
        (0.013, 0.45),
        (0.019, 0.32),
        (0.027, 0.24),
        (0.034, 0.18),
        (0.041, 0.13),
        (0.053, 0.10),
        (0.067, 0.07),
    ]
    pd = int(predelay * SR)
    for d, a in er:
        i = pd + int(d * SR)
        if 0 <= i < n:
            ir[i] += a
    ir[0] = 0.0
    # normalize IR energy a bit
    ir /= np.sqrt(np.sum(ir ** 2) + 1e-12) * 0.55
    return ir


def apply_reverb(buf: np.ndarray, mix: float = 0.32) -> np.ndarray:
    ir_l = make_ir(rt60=1.95, predelay=0.015, seed=3)
    ir_r = make_ir(rt60=2.05, predelay=0.018, seed=11)
    wet = np.zeros_like(buf)
    wet[:, 0] = fftconvolve(buf[:, 0], ir_l, mode="full")[: buf.shape[0]]
    wet[:, 1] = fftconvolve(buf[:, 1], ir_r, mode="full")[: buf.shape[0]]
    # slight cross
    wet_x = wet.copy()
    wet[:, 0] = 0.85 * wet_x[:, 0] + 0.15 * wet_x[:, 1]
    wet[:, 1] = 0.85 * wet_x[:, 1] + 0.15 * wet_x[:, 0]
    return buf * (1.0 - mix) + wet * mix


def soft_limiter(x: np.ndarray, thresh: float = 0.95) -> np.ndarray:
    # tanh soft clip around thresh
    return thresh * np.tanh(x / thresh)


# ---------------------------------------------------------------------------
# Score
# ---------------------------------------------------------------------------

def build_score() -> np.ndarray:
    buf = np.zeros((N, 2), dtype=np.float64)

    # ========== 0–10  delicate / wonder, gust swell at end ==========
    # Soft Gmaj7 pad under the dew-drop
    add_stereo(
        buf,
        pad_chord(
            [hz("G2"), hz("D3"), hz("B3"), hz("D4"), hz("F#4")],
            dur=7.4, amp=0.055, attack=1.8, release=2.2, brightness=0.75, vibrato=0.25,
        ),
        0.15,
    )
    # Very soft meadow breeze
    add_stereo(buf, wind_layer(8.0, 180, 1600, amp=0.035, attack=1.6, release=2.0, lfo_hz=0.18), 0.0)

    # Celesta dew-drop motif (sparse, high) — looking into the lens
    add_mono(buf, celesta(hz("B5"), 3.2, 0.42), 1.05, pan=-0.15)
    add_mono(buf, celesta(hz("D6"), 3.2, 0.38), 2.25, pan=0.18)
    add_mono(buf, celesta(hz("E6"), 3.8, 0.48), 3.55, pan=-0.08)
    add_mono(buf, piano(hz("G4"), 4.0, 0.28), 4.70, pan=0.05)  # grounding under the drop
    add_mono(buf, celesta(hz("G5"), 3.0, 0.28), 5.15, pan=0.22)

    # Gust swell ~6.2–9.5, she grabs the seed and lifts off
    add_stereo(buf, wind_layer(5.2, 120, 2800, amp=0.16, attack=0.7, release=1.8, lfo_hz=0.55), 6.05)
    # Rising harp/celesta arpeggio (seed lifting)
    rising = [
        (6.35, "G4", 0.40, -0.3),
        (6.62, "B4", 0.44, -0.15),
        (6.86, "D5", 0.50, 0.0),
        (7.08, "G5", 0.55, 0.12),
        (7.28, "B5", 0.58, 0.22),
        (7.48, "D6", 0.62, 0.32),
        (7.72, "G6", 0.50, 0.18),
        (8.05, "B6", 0.32, -0.1),
    ]
    for t0, nm, vel, pan in rising:
        add_mono(buf, harp(hz(nm), 2.2, vel), t0, pan=pan)
        if nm.endswith("5") or nm.endswith("6"):
            add_mono(buf, celesta(hz(nm), 2.4, vel * 0.7), t0 + 0.02, pan=pan * 0.6)

    # Strings swell into flight (enter under the gust)
    add_stereo(
        buf,
        pad_chord(
            [hz("C3"), hz("G3"), hz("E4"), hz("G4"), hz("D5")],
            dur=5.0, amp=0.10, attack=1.6, release=1.8, brightness=0.95, vibrato=0.4,
        ),
        7.0,
    )

    # ========== 10–20  soaring flight theme ==========
    # Wind of flight, lighter than the gust
    add_stereo(buf, wind_layer(11.0, 200, 2200, amp=0.07, attack=1.2, release=1.6, lfo_hz=0.3), 9.2)

    # Harmonic beds (G – C – Em – D – G – C – Am – D, ~1.5–2s each, overlapping)
    beds = [
        (9.6, 3.6, ["G2", "D3", "B3", "D4", "G4"], 0.13, 0.9),
        (12.6, 3.4, ["C3", "G3", "E4", "G4", "C5"], 0.14, 1.0),
        (15.4, 3.2, ["E3", "B3", "G4", "B4"], 0.13, 0.95),
        (17.8, 3.0, ["D3", "A3", "F#4", "A4", "D5"], 0.12, 0.9),
    ]
    for t0, dur, names, amp, br in beds:
        add_stereo(
            buf,
            pad_chord([hz(x) for x in names], dur=dur, amp=amp, attack=0.9, release=1.5, brightness=br, vibrato=0.4),
            t0,
        )

    # Low warm support
    add_stereo(buf, cello_drone(hz("G2"), 8.8, amp=0.06, attack=1.4, release=1.8), 10.0)

    # Flight theme — first statement (mid), strings-like piano + celesta sparkle
    # Phrase: B4 D5 E5 | G5 F#5 E5 | D5 B4 A4 | G4
    theme1 = [
        (10.45, "B4", 0.72, 0.7, -0.12),
        (11.15, "D5", 0.68, 0.6, 0.05),
        (11.55, "E5", 0.80, 1.1, 0.10),
        (12.55, "G5", 0.78, 0.7, 0.18),
        (13.20, "F#5", 0.62, 0.5, 0.05),
        (13.55, "E5", 0.70, 1.0, -0.08),
        (14.55, "D5", 0.68, 0.6, -0.15),
        (15.20, "B4", 0.58, 0.5, -0.05),
        (15.55, "A4", 0.66, 1.0, 0.08),
        (16.50, "G4", 0.74, 1.6, 0.00),
    ]
    for t0, nm, vel, dur, pan in theme1:
        add_mono(buf, piano(hz(nm), dur + 0.8, vel), t0, pan=pan)
        # octave sparkle, quieter
        add_mono(buf, celesta(hz(nm) * 2, dur, vel * 0.38), t0 + 0.015, pan=-pan * 0.5)

    # Second statement, a little higher / more open, then darkens toward the wall
    theme2 = [
        (17.15, "D5", 0.70, 0.6, -0.1),
        (17.80, "E5", 0.66, 0.45, 0.0),
        (18.15, "G5", 0.78, 0.7, 0.12),
        (18.80, "A5", 0.72, 0.5, 0.18),
        (19.15, "B5", 0.70, 0.9, 0.10),
        (19.85, "A5", 0.50, 1.2, -0.05),  # hanging, slightly unresolved into the wall
    ]
    for t0, nm, vel, dur, pan in theme2:
        add_mono(buf, piano(hz(nm), dur + 0.6, vel * 0.9), t0, pan=pan)
        add_mono(buf, celesta(hz(nm), dur, vel * 0.42), t0 + 0.01, pan=-pan * 0.4)

    # A hint of unease from ~19.4: add a soft dissonant high (C natural against B)
    add_stereo(
        buf,
        pad_chord([hz("D3"), hz("A3"), hz("C5"), hz("G5")], dur=3.4, amp=0.07, attack=1.1, release=1.4, brightness=0.7),
        19.3,
    )

    # ========== 20–30  glass impact, then uneasy handprint discovery ==========
    # Wind thins as the wall appears (~22.0), then is cut by the hit
    add_stereo(buf, wind_layer(3.0, 150, 2400, amp=0.09, attack=0.4, release=0.35, lfo_hz=0.7), 20.4)

    # Hanging thin pad into the wall
    add_stereo(
        buf,
        pad_chord([hz("G3"), hz("D4"), hz("A4")], dur=2.8, amp=0.07, attack=0.5, release=0.45, brightness=0.6),
        20.4,
    )

    # GLASS STINGER — wall is in frame at 22.0, collision ~22.55
    add_stereo(buf, glass_stinger(), 22.52, gain=1.0)

    # After impact: uneasy E-minor world, B pedal, a little sour (F natural / C)
    add_stereo(
        buf,
        pad_chord(
            [hz("E2"), hz("B2"), hz("G3"), hz("D4")],
            dur=5.6, amp=0.055, attack=1.0, release=2.2, brightness=0.55, vibrato=0.2,
        ),
        22.85,
    )
    add_stereo(buf, cello_drone(hz("E2"), 8.2, amp=0.048, attack=1.0, release=2.2), 23.0)

    # Sparse, slower motif fragments — discovery, not panic
    # She rises, approaches the glass (~25–28), presses her palm, handprints appear (~28)
    add_mono(buf, piano(hz("E4"), 2.8, 0.34), 24.35, pan=-0.2)
    add_mono(buf, piano(hz("G4"), 2.8, 0.32), 25.40, pan=-0.05)
    add_mono(buf, piano(hz("B4"), 3.4, 0.30), 26.55, pan=0.12)
    # Questioning inversion of the opening motif
    add_mono(buf, celesta(hz("E5"), 2.6, 0.36), 27.15, pan=0.2)
    add_mono(buf, celesta(hz("D5"), 2.4, 0.30), 27.85, pan=0.05)
    # Handprints realization (~28–30): a hanging, unresolved chime cluster
    add_mono(buf, celesta(hz("G5"), 3.5, 0.34), 28.25, pan=-0.18)
    add_mono(buf, celesta(hz("C6"), 3.8, 0.28), 28.42, pan=0.22)  # slightly sour against G
    add_mono(buf, piano(hz("C4"), 4.0, 0.26), 28.55, pan=0.0)

    add_stereo(
        buf,
        pad_chord(
            [hz("C3"), hz("G3"), hz("B3"), hz("E4"), hz("G4")],
            dur=5.0, amp=0.055, attack=1.4, release=2.2, brightness=0.6, vibrato=0.2,
        ),
        27.8,
    )

    # ========== 30–40  tension / dread, giant face & dropper ==========
    add_stereo(buf, high_air(14.5, amp=0.040), 29.2)
    add_stereo(buf, cello_drone(hz("E1"), 11.6, amp=0.09, attack=2.0, release=1.5), 29.0)
    add_stereo(buf, heartbeat(10.8, bpm=66, amp=0.032), 30.2)

    # Harmonic pressure: Em → Em(maj7) → C/E → a tense B7-ish cluster, slowly rising
    add_stereo(
        buf,
        pad_chord([hz("E2"), hz("B2"), hz("E3"), hz("G3"), hz("B3")], dur=4.4, amp=0.06, attack=1.8, release=1.4, brightness=0.5),
        29.4,
    )
    add_stereo(
        buf,
        pad_chord([hz("E2"), hz("B2"), hz("D#4"), hz("G4")], dur=3.6, amp=0.08, attack=1.5, release=1.2, brightness=0.6),
        33.4,
    )
    # Face fills the frame ~35–40, pipette descends: tighten
    add_stereo(
        buf,
        pad_chord([hz("F2"), hz("C3"), hz("G#3"), hz("C4"), hz("E4")], dur=3.4, amp=0.11, attack=1.2, release=1.0, brightness=0.7),
        36.2,
    )
    add_stereo(
        buf,
        pad_chord([hz("B1"), hz("F2"), hz("A3"), hz("D#4"), hz("F#4")], dur=4.0, amp=0.15, attack=1.1, release=1.1, brightness=0.75),
        38.4,
    )
    # High tense whisper tones (not melody)
    add_stereo(
        buf,
        pad_chord([hz("B4"), hz("D#5"), hz("F#5")], dur=7.2, amp=0.035, attack=2.2, release=1.6, brightness=1.15, vibrato=0.5),
        33.0,
    )
    add_mono(buf, celesta(hz("F5"), 2.8, 0.18), 35.2, pan=-0.35)
    add_mono(buf, celesta(hz("G#5"), 2.6, 0.16), 36.8, pan=0.38)
    add_mono(buf, celesta(hz("B5"), 3.0, 0.20), 38.6, pan=0.15)
    add_mono(buf, piano(hz("F#3"), 3.2, 0.30), 38.9, pan=-0.1)

    # ========== 40–50  build to climax, dew drop pressed to glass ==========
    # She turns and acts: motif returns, determined, climbing
    add_stereo(buf, cello_drone(hz("E2"), 4.2, amp=0.08, attack=0.6, release=1.2), 40.0)

    add_stereo(
        buf,
        pad_chord([hz("E2"), hz("B2"), hz("G3"), hz("E4")], dur=2.8, amp=0.11, attack=0.7, release=0.9, brightness=0.75),
        40.2,
    )
    add_stereo(
        buf,
        pad_chord([hz("F#2"), hz("C#3"), hz("A3"), hz("F#4")], dur=2.5, amp=0.12, attack=0.6, release=0.8, brightness=0.85),
        42.4,
    )
    add_stereo(
        buf,
        pad_chord([hz("G2"), hz("D3"), hz("B3"), hz("G4"), hz("D5")], dur=2.6, amp=0.14, attack=0.55, release=0.7, brightness=0.95),
        44.3,
    )
    # Peak warmth as her face fills the dew-drop lens ~46–50
    add_stereo(
        buf,
        pad_chord([hz("G2"), hz("D3"), hz("B3"), hz("F#4"), hz("A4"), hz("D5")], dur=5.6, amp=0.185, attack=0.8, release=2.4, brightness=1.08, vibrato=0.35),
        46.0,
    )
    add_stereo(buf, cello_drone(hz("G2"), 8.0, amp=0.08, attack=0.8, release=2.5), 45.8)

    # Determined restatement of the horizon theme, starting as she lifts the drop (~43)
    climax = [
        (40.85, "B3", 0.62, 0.7, -0.1),
        (41.50, "D4", 0.66, 0.55, 0.0),
        (41.90, "E4", 0.74, 1.0, 0.08),
        (43.05, "G4", 0.80, 0.7, -0.05),   # she holds the dew drop
        (43.70, "A4", 0.78, 0.55, 0.1),
        (44.10, "B4", 0.86, 1.1, 0.05),    # presses it to the glass
        (45.20, "D5", 0.82, 0.8, 0.12),
        (45.90, "E5", 0.78, 0.6, 0.18),
        (46.30, "G5", 0.88, 1.6, 0.00),    # face in the lens — peak
        (47.80, "F#5", 0.64, 1.0, -0.1),
        (48.40, "D5", 0.60, 1.6, 0.05),
        (49.40, "B4", 0.48, 2.0, -0.08),
    ]
    for t0, nm, vel, dur, pan in climax:
        add_mono(buf, piano(hz(nm), dur + 1.0, vel), t0, pan=pan)
        if hz(nm) >= hz("G4"):
            add_mono(buf, celesta(hz(nm), dur, vel * 0.45), t0 + 0.02, pan=-pan * 0.4)

    # A high answering chime as her magnified eye meets ours
    add_mono(buf, celesta(hz("B5"), 3.2, 0.40), 46.45, pan=0.25)
    add_mono(buf, celesta(hz("D6"), 3.4, 0.32), 46.70, pan=-0.2)

    # ========== 50–60  release, calm, hopeful resolve, fade ==========
    # Pull-back into the lab: air goes quiet, harmony opens and thins
    add_stereo(
        buf,
        pad_chord(
            [hz("G2"), hz("D3"), hz("A3"), hz("B3"), hz("F#4")],
            dur=5.4, amp=0.09, attack=1.2, release=2.6, brightness=0.8, vibrato=0.25,
        ),
        50.0,
    )
    add_stereo(
        buf,
        pad_chord(
            [hz("G2"), hz("D3"), hz("B3"), hz("D4"), hz("F#4"), hz("A4")],
            dur=7.2, amp=0.07, attack=2.0, release=3.2, brightness=0.7, vibrato=0.2,
        ),
        53.4,
    )
    add_stereo(buf, cello_drone(hz("G2"), 7.5, amp=0.045, attack=1.5, release=3.0), 52.0)

    # Opening dew-drop motif returns, slower and warmer (researcher looking through a lens)
    add_mono(buf, celesta(hz("B5"), 3.6, 0.36), 51.15, pan=-0.12)
    add_mono(buf, celesta(hz("D6"), 3.6, 0.30), 52.45, pan=0.16)
    add_mono(buf, piano(hz("G4"), 4.5, 0.32), 52.90, pan=0.0)
    add_mono(buf, celesta(hz("E6"), 4.2, 0.34), 53.85, pan=-0.05)

    # Seed floating up ~55–57: a single rising figure
    add_mono(buf, harp(hz("D5"), 2.4, 0.36), 55.05, pan=-0.2)
    add_mono(buf, celesta(hz("G5"), 3.0, 0.34), 55.40, pan=0.05)
    add_mono(buf, celesta(hz("D6"), 3.6, 0.28), 55.85, pan=0.2)
    add_mono(buf, harp(hz("G6"), 3.2, 0.22), 56.35, pan=0.12)

    # Final hanging Gmaj9
    add_mono(buf, piano(hz("G3"), 5.0, 0.28), 56.8, pan=0.0)
    add_mono(buf, celesta(hz("A5"), 4.0, 0.18), 57.15, pan=0.18)
    add_mono(buf, celesta(hz("G5"), 4.2, 0.22), 57.55, pan=-0.1)

    # Master fade out over the last ~3.2s (already some release; ensure silence at 60)
    fade_n = int(3.2 * SR)
    fade = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fade_n))
    buf[-fade_n:] *= fade[:, None]
    # Tiny fade in
    fi = int(0.25 * SR)
    buf[:fi] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi)))[:, None]

    return buf


def main():
    import argparse

    ap = argparse.ArgumentParser(description="Synthesize the original 60s score (48 kHz stereo float WAV).")
    ap.add_argument("--out", default="score_raw.wav", help="output WAV path (default: score_raw.wav)")
    ap.add_argument("--preview", default=None, help="optional 16-bit WAV for quick listening")
    args = ap.parse_args()

    print("composing…")
    dry = build_score()
    peak = np.max(np.abs(dry))
    print(f"dry peak: {peak:.3f}")
    # Headroom before reverb
    dry = dry / max(peak, 1e-9) * 0.45
    print("reverb…")
    wet = apply_reverb(dry, mix=0.34)
    sos_hp = butter(2, 35.0, btype="high", fs=SR, output="sos")
    wet[:, 0] = sosfilt(sos_hp, wet[:, 0])
    wet[:, 1] = sosfilt(sos_hp, wet[:, 1])
    wet = soft_limiter(wet, thresh=0.97)
    peak = np.max(np.abs(wet))
    print(f"wet peak: {peak:.3f}")
    # Leave headroom for loudnorm
    wet = wet / max(peak, 1e-9) * 0.80
    wavfile.write(args.out, SR, wet.astype(np.float32))
    print("wrote", args.out)
    if args.preview:
        pcm = np.clip(wet * 32767.0, -32768, 32767).astype(np.int16)
        wavfile.write(args.preview, SR, pcm)
        print("wrote", args.preview)
    print("done")


if __name__ == "__main__":
    main()
