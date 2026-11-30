import sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 15.0
FD = '../../../fontlar-gecici/'
RED = np.array([39, 30, 236], np.float32) / 255  # BGR
rng = np.random.default_rng(7)

def font(name, size): return ImageFont.truetype(FD + name, size)

def text_rgba(txt, fnt, color=(255, 255, 255), spacing=0):
    d = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    if spacing:
        ws = [d.textlength(c, font=fnt) for c in txt]
        w = int(sum(ws) + spacing * (len(txt) - 1)) + 20
    else:
        w = int(d.textlength(txt, font=fnt)) + 20
    a, de = fnt.getmetrics()
    h = a + de + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if spacing:
        x = 10
        for c, cw in zip(txt, ws):
            dr.text((x, 20), c, font=fnt, fill=color + (255,)); x += cw + spacing
    else:
        dr.text((10, 20), txt, font=fnt, fill=color + (255,))
    a = np.asarray(im).astype(np.float32) / 255
    a = a[..., [2, 1, 0, 3]]
    ys, xs = np.where(a[..., 3] > 0.01)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

def load(path, width):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if im.shape[2] == 3: im = np.dstack([im, np.ones(im.shape[:2], np.float32)])
    h = int(im.shape[0] * width / im.shape[1])
    return cv2.resize(im, (width, h), interpolation=cv2.INTER_AREA)

def over(dst, src, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.001: return
    if abs(scale - 1) > 1e-3:
        src = cv2.resize(src, (max(1, int(src.shape[1] * scale)), max(1, int(src.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    h, w = src.shape[:2]; x0 = int(round(cx - w / 2)); y0 = int(round(cy - h / 2))
    sx0, sy0 = max(0, -x0), max(0, -y0); dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = min(W, x0 + w), min(H, y0 + h)
    if dx1 <= dx0 or dy1 <= dy0: return
    s = src[sy0:sy0 + dy1 - dy0, sx0:sx0 + dx1 - dx0]
    a = s[..., 3:4] * alpha
    dst[dy0:dy1, dx0:dx1] = dst[dy0:dy1, dx0:dx1] * (1 - a) + s[..., :3] * a

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def ramp(t, a, b): return ease((t - a) / (b - a))
def outback(x):
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# --- background
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = np.clip(1 - 0.75 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.6)) ** 2), 0, 1)
BG = np.dstack([0.045 + 0.05 * vig, 0.045 + 0.05 * vig, 0.05 + 0.055 * vig]).astype(np.float32)

# --- diplomas
DW = 1000
d1 = load('d1.jpg', DW)
g = d1[..., :3].mean(2, keepdims=True); d1[..., :3] = g * 0.55 + d1[..., :3] * 0.45
d1[..., :3] = d1[..., :3] * np.array([0.86, 0.95, 1.02])  # warm aged
d2 = load('d2.jpg', DW)

def shadowed(img):
    h, w = img.shape[:2]; p = 60
    out = np.zeros((h + 2 * p, w + 2 * p, 4), np.float32)
    sh = np.zeros((h + 2 * p, w + 2 * p), np.float32); sh[p + 18:p + h + 18, p:p + w] = 1
    sh = cv2.GaussianBlur(sh, (0, 0), 22) * 0.75
    out[..., 3] = sh
    a = img[..., 3:4]
    region = out[p:p + h, p:p + w]
    region[..., :3] = img[..., :3] * a + region[..., :3] * (1 - a)
    region[..., 3] = a[..., 0] + region[..., 3] * (1 - a[..., 0])
    return out
D1 = shadowed(d1); D2 = shadowed(d2)

# --- stamp "İPTAL"
def make_stamp():
    sw, sh = 760, 300
    im = Image.new('RGBA', (sw, sh), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    col = (236, 30, 39, 255)
    dr.rounded_rectangle((8, 8, sw - 8, sh - 8), 26, outline=col, width=14)
    dr.rounded_rectangle((34, 34, sw - 34, sh - 34), 16, outline=col, width=5)
    f = font('Montserrat-900.ttf', 190)
    tw = dr.textlength('İPTAL', font=f)
    dr.text(((sw - tw) / 2, sh / 2 - 118), 'İPTAL', font=f, fill=col)
    a = np.asarray(im).astype(np.float32) / 255; a = a[..., [2, 1, 0, 3]]
    n = cv2.GaussianBlur(rng.random((sh, sw)).astype(np.float32), (0, 0), 1.6)
    n2 = cv2.resize(rng.random((sh // 12, sw // 12)).astype(np.float32), (sw, sh))
    grunge = np.clip((n * 0.6 + n2 * 0.4 - 0.22) * 3.2, 0, 1)
    a[..., 3] *= 0.25 + 0.75 * grunge
    M = cv2.getRotationMatrix2D((sw / 2, sh / 2), 11, 1.0)
    big = np.zeros((sh + 260, sw + 120, 4), np.float32)
    big[130:130 + sh, 60:60 + sw] = a
    M = cv2.getRotationMatrix2D((big.shape[1] / 2, big.shape[0] / 2), 11, 1.0)
    return cv2.warpAffine(big, M, (big.shape[1], big.shape[0]), flags=cv2.INTER_LINEAR)
STAMP = make_stamp()

# --- burn-away noise over the diploma+stamp block
BURN_N = cv2.GaussianBlur(rng.random((D1.shape[0] // 8, D1.shape[1] // 8)).astype(np.float32), (0, 0), 2)
BURN_N = cv2.resize(BURN_N, (D1.shape[1], D1.shape[0]), interpolation=cv2.INTER_CUBIC)
BURN_N = (BURN_N - BURN_N.min()) / (BURN_N.max() - BURN_N.min())
BURN_N = BURN_N * 0.85 + 0.15 * (1 - np.linspace(0, 1, D1.shape[0])[:, None])

# --- texts
f_small = font('Montserrat-700.ttf', 44)
f_mid = font('Montserrat-800.ttf', 92)
f_big = font('Montserrat-900.ttf', 158)
T = {
    'iu': text_rgba('İSTANBUL ÜNİVERSİTESİ  ·  1995', f_small, (205, 192, 170), spacing=6),
    'iptal_ettiler': text_rgba('İptal ettiler.', f_mid),
    'vub': text_rgba('BRÜKSEL  ·  2026', f_small, (190, 210, 235), spacing=6),
    'vazgecmedi': text_rgba('Vazgeçmedi.', f_mid),
    'g1': text_rgba('GERÇEK', f_big),
    'g2': text_rgba('MÜHÜRLE', f_big),
    'g3': text_rgba('SİLİNMEZ.', f_big, (236, 30, 39)),
    'unvan': text_rgba('DİDİM GENÇLİK KOLLARI BAŞKANI', font('Montserrat-600.ttf', 26), (255, 235, 235), spacing=4),
}
LOGO = load('logo-beyaz.png', 330)
IMZA = load('imza-beyaz.png', 470)
RED_BG = np.dstack([np.full((H, W), 39 / 255), np.full((H, W), 30 / 255), np.full((H, W), 236 / 255)]).astype(np.float32)
RED_BG = RED_BG * (0.78 + 0.22 * vig[..., None])

GRAIN = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 0.022 for _ in range(6)]

def frame(i):
    t = i / FPS
    img = BG.copy()
    cy = H * 0.47
    # shake
    sx = sy = 0.0
    if 2.75 <= t < 3.6:
        k = (3.6 - t) / 0.85
        sx = math.sin(t * 95) * 22 * k; sy = math.cos(t * 81) * 16 * k
    # ---- scene A/B/C : old diploma
    if t < 6.4:
        a = ramp(t, 0.1, 1.0)
        z = 1.0 + 0.06 * ramp(t, 0, 4.6)
        block = D1.copy()
        # stamp slam
        if t >= 2.55:
            p = (t - 2.55) / 0.2
            sc = 2.4 - 1.4 * ease(p) if p < 1 else 1.0
            sa = min(1, p * 1.4)
            st = STAMP
            if abs(sc - 1) > 1e-3:
                st = cv2.resize(STAMP, (int(STAMP.shape[1] * sc), int(STAMP.shape[0] * sc)))
            # paste stamp onto block center (multiply-ish)
            bh, bw = block.shape[:2]; h2, w2 = st.shape[:2]
            x0 = bw // 2 - w2 // 2 + 40; y0 = bh // 2 - h2 // 2 + 30
            xs0, ys0 = max(0, -x0), max(0, -y0); xd0, yd0 = max(0, x0), max(0, y0)
            xd1, yd1 = min(bw, x0 + w2), min(bh, y0 + h2)
            s = st[ys0:ys0 + yd1 - yd0, xs0:xs0 + xd1 - xd0]
            aa = s[..., 3:4] * sa
            reg = block[yd0:yd1, xd0:xd1]
            reg[..., :3] = reg[..., :3] * (1 - aa * 0.9) + s[..., :3] * aa * 0.9
            reg[..., 3:4] = np.maximum(reg[..., 3:4], aa)
        # burn away
        if t >= 4.7:
            th = ramp(t, 4.7, 6.2) * 1.08
            n = BURN_N
            keep = np.clip((n - th) / 0.04, 0, 1)
            edge = np.clip(1 - np.abs(n - th) / 0.05, 0, 1) * (th > 0.001)
            block[..., 3] *= keep
            glow = edge[..., None] * np.array([0.15, 0.45, 1.0], np.float32)
            block[..., :3] = block[..., :3] + glow
            block[..., 3] = np.maximum(block[..., 3], edge * 0.9)
        over(img, block, W / 2 + sx, cy + sy, a, z)
        # flash
        if 2.75 <= t < 2.95:
            img += (1 - (t - 2.75) / 0.2) * 0.35
        over(img, T['iu'], W / 2, cy - 430, ramp(t, 0.5, 1.2) * (1 - ramp(t, 4.4, 5.0)))
        over(img, T['iptal_ettiler'], W / 2 + sx, cy + 460 + sy, ramp(t, 3.0, 3.4) * (1 - ramp(t, 4.6, 5.2)), 0.9 + 0.1 * outback((t - 3.0) / 0.4))
    # ---- scene D : new diploma
    if 6.2 <= t < 10.0:
        a = ramp(t, 6.3, 7.2) * (1 - ramp(t, 9.4, 9.9))
        z = 1.05 - 0.05 * ramp(t, 6.3, 9.8)
        block = D2.copy()
        # light sweep
        if 7.3 <= t < 8.6:
            p = (t - 7.3) / 1.3
            bh, bw = block.shape[:2]
            yy2, xx2 = np.mgrid[0:bh, 0:bw].astype(np.float32)
            pos = -400 + p * (bw + 800)
            band = np.exp(-(((xx2 + yy2 * 0.45) - pos) / 70) ** 2) * 0.45
            block[..., :3] = np.clip(block[..., :3] + band[..., None] * block[..., 3:4], 0, 1)
        over(img, block, W / 2, cy, a, z)
        over(img, T['vub'], W / 2, cy - 440, ramp(t, 7.0, 7.6) * (1 - ramp(t, 9.3, 9.8)))
        over(img, T['vazgecmedi'], W / 2, cy + 470, ramp(t, 7.9, 8.3) * (1 - ramp(t, 9.3, 9.8)), 0.9 + 0.1 * outback((t - 7.9) / 0.4))
    # ---- scene E : kinetic text
    if 9.9 <= t < 12.7:
        fo = 1 - ramp(t, 12.25, 12.6)
        for k, (key, t0, y) in enumerate([('g1', 10.05, H * 0.40), ('g2', 10.5, H * 0.40 + 175), ('g3', 10.95, H * 0.40 + 350)]):
            p = (t - t0) / 0.35
            if p > 0:
                over(img, T[key], W / 2, y, min(1, p * 2) * fo, 1.25 - 0.25 * ease(p))
    # ---- scene F : end card
    if t >= 12.5:
        a = ramp(t, 12.5, 12.95)
        img = img * (1 - a) + RED_BG * a
        s = 0.94 + 0.06 * ease((t - 12.5) / 0.8)
        over(img, LOGO, W / 2, H * 0.40, ramp(t, 12.7, 13.2), s)
        over(img, IMZA, W / 2, H * 0.40 + 330, ramp(t, 13.0, 13.5), s)
        over(img, T['unvan'], W / 2, H * 0.40 + 480, ramp(t, 13.2, 13.7))
    img = img + GRAIN[i % len(GRAIN)][..., None]
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)

def sfx():
    sr = 44100; n = int(DUR * sr); a = np.zeros(n, np.float32)
    # stamp thump at 2.75s
    s = int(2.75 * sr); L = int(0.6 * sr); tt = np.arange(L) / sr
    thump = np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 7)
    noise = rng.normal(0, 1, L) * np.exp(-tt * 40) * 0.5
    a[s:s + L] += (thump + noise) * 0.9
    # burn whoosh 4.7-6.2
    s = int(4.7 * sr); L = int(1.6 * sr); tt = np.arange(L) / sr
    wn = rng.normal(0, 1, L).astype(np.float32)
    wn = np.convolve(wn, np.ones(30) / 30, 'same')
    env = np.sin(np.pi * tt / tt[-1]) ** 2
    a[s:s + L] += wn * env * 0.6
    # soft hits on text
    for t0 in (10.05, 10.5, 10.95, 12.7):
        s = int(t0 * sr); L = int(0.35 * sr); tt = np.arange(L) / sr
        a[s:s + L] += np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 12) * 0.7
    a = np.clip(a / max(1e-6, np.abs(a).max()) * 0.85, -1, 1)
    import wave
    with wave.open('sfx.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((a * 32767).astype(np.int16).tobytes())

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        for tsec in map(float, sys.argv[2:]):
            cv2.imwrite(f'prev-{tsec:05.2f}.png', cv2.resize(frame(int(tsec * FPS)), (360, 640)))
        sys.exit()
    sfx()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', 'sfx.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'mühür-reels.mp4'], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
    print('ok')
