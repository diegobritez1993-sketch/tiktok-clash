"""Motor VOZ EN OFF (desde el 19/12/2026, estilo pedido por Diego).

Diego graba solo la voz (audio) + grabaciones de pantalla del juego. Este motor arma un vertical 1080x1920 a 60 fps:
  - voz original de Diego (sin cambiar el tono) acelerada a 1,3x por defecto (`tempo`, pedido de Diego 19/12: le da
    dinamismo), limpia (pasa-altos, reducción de ruido, compresor, normalización) y con pausas largas acortadas;
  - tomas a pantalla completa (recorte 9:16 del juego con zoom/paneo por keyframes, superresolución FSRCNN) o
    "card" (la pantalla entera, ej. menús, sobre fondo difuminado, con acercamiento lento);
  - texto palabra por palabra estilo Clash (Lilita One, blanco con borde negro, palabras clave en amarillo);
  - carteles (pill) con fechas/datos, stickers/arte del kit, flash + whoosh en cortes, "CLASH OF CLANS" al inicio.
Los subtítulos se alinean al guion (no hay modelo de transcripción): las frases se anclan a las pausas de la voz.

Config (dict): audio, script [frases], anchors [inicio de cada frase, opcional, si align() se corre], keywords {palabra}, shots [dict(t0,t1,src,mode,a,b,...)] con t en segundos del
audio YA editado; pills [dict(t0,t1,text,color)]; stickers [dict(t0,t1,path,x,y,h)].
  shot: src=archivo, s0=segundo de inicio en el src, speed=1, mode="full" (a=(cx,cy,h) b=(cx,cy,h) en px del src)
        o "card" (z0, z1 escala).
"""
import os, re, math, json, subprocess, sys, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W, H, FPS = 1080, 1920, 60
FONT = os.path.join(HERE, 'fonts', 'LilitaOne-Regular.ttf')
SRM = os.path.join(HERE, 'modelos', 'FSRCNN_x4.pb')
_SR = None


def sh(c): return subprocess.run(c, check=True, capture_output=True, text=True)


def silences(wav, db=-38, d=0.25):
    r = subprocess.run(['ffmpeg', '-i', wav, '-af', f'silencedetect=n={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)


# ---------------- audio ----------------
def prep_audio(src, work, max_pause=0.38, pad=0.1, db=-38, tempo=1.0, tal_cual=False):
    raw = os.path.join(work, 'voz_raw.wav')
    # tal_cual (pedido de Diego 21/12, graba con micrófono): solo velocidad, sin limpieza, compresor ni normalización
    sh(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', '48000', '-af',
        f'atempo={tempo}' if tal_cual else f'highpass=f=80,afftdn=nf=-28,atempo={tempo},'
        'acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9', raw])
    D = dur(raw); sil = [(s, e if e is not None else D) for s, e in silences(raw, db)]
    keep, t = [], 0.0
    for s, e in sil:
        a, b = (s + pad if s > 0.01 else max(0, e - 0.15)), (e - pad if e < D - 0.01 else s + 0.25)
        if s <= 0.01: t = max(0, e - 0.15); continue
        if e >= D - 0.01:
            keep.append((t, min(D, s + 0.3))); t = None; break
        if e - s > max_pause:
            keep.append((t, s + max_pause / 2)); t = e - max_pause / 2
    if t is not None: keep.append((t, D))
    parts = ''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];' for i, (a, b) in enumerate(keep))
    out = os.path.join(work, 'voz.wav')
    sh(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-filter_complex',
        parts + ''.join(f'[a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=0:a=1[o]', '-map', '[o]', out])
    return out


def align(wav, script, db=-38, anchors=None):
    """Palabras del guion con tiempos: frases ancladas a pausas, palabras repartidas por letras en los tramos con voz."""
    D = dur(wav); sil = [(s, e if e is not None else D) for s, e in silences(wav, db, 0.12)]
    voiced, t = [], 0.0
    for s, e in sil:
        if s > t + 0.02: voiced.append((t, s))
        t = e
    if t < D - 0.02: voiced.append((t, D))
    V = sum(b - a for a, b in voiced)
    def at(v):  # tiempo real a partir de tiempo "con voz"
        acc = 0
        for a, b in voiced:
            if v <= acc + (b - a): return a + (v - acc)
            acc += b - a
        return voiced[-1][1]
    sents = [s.split() for s in script]
    wts = [[len(w) + 1.2 for w in s] for s in sents]
    tot = sum(map(sum, wts))
    # límites proporcionales y anclaje a la pausa más cercana
    bounds, acc = [0.0], 0
    gaps = [(voiced[i][1], voiced[i + 1][0]) for i in range(len(voiced) - 1)]
    for k in range(len(sents) - 1):
        acc += sum(wts[k]); tb = at(V * acc / tot)
        best = min(gaps, key=lambda g: abs((g[0] + g[1]) / 2 - tb)) if gaps else None
        if best and abs((best[0] + best[1]) / 2 - tb) < 1.6 and best[1] > bounds[-1] + 0.4: bounds.append(best[1])
        else: bounds.append(tb)
    bounds.append(D)
    if anchors: bounds = [0.0] + list(anchors)[1:] + [D]  # inicio de cada frase puesto a mano (s del audio editado)
    words = []
    for k, s in enumerate(sents):
        a, b = bounds[k], bounds[k + 1]
        seg = [(max(x, a), min(y, b)) for x, y in voiced if min(y, b) > max(x, a)] or [(a, b)]
        sv = sum(y - x for x, y in seg); tw = sum(wts[k]); acc = 0
        def at2(v):
            c = 0
            for x, y in seg:
                if v <= c + (y - x): return x + (v - c)
                c += y - x
            return seg[-1][1]
        for w, wt in zip(s, wts[k]):
            words.append([at2(sv * acc / tw), at2(sv * (acc + wt) / tw), w, k]); acc += wt
    return words, bounds


# ---------------- gráficos ----------------
def text_rgba(text, size, fill=(255, 255, 255), stroke=(0, 0, 0), sw=10, glow=None):
    f = ImageFont.truetype(FONT, size); bb = f.getbbox(text, stroke_width=sw)
    pad = 36; im = Image.new('RGBA', (bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad + 10), (0, 0, 0, 0))
    pos = (pad - bb[0], pad - bb[1])
    if glow:
        g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(pos, text, font=f, fill=glow, stroke_width=sw + 8, stroke_fill=glow)
        im = Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(12)))
    sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh_).text((pos[0], pos[1] + 7), text, font=f, fill=(0, 0, 0, 200), stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    im = Image.alpha_composite(im, sh_)
    l = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(l).text(pos, text, font=f, fill=fill + (255,), stroke_width=sw, stroke_fill=stroke + (255,))
    return np.array(Image.alpha_composite(im, l))


def pill_rgba(text, color, size=64):
    t = text_rgba(text, size, (255, 255, 255), sw=6)
    h, w = t.shape[:2]; im = Image.new('RGBA', (w + 20, h + 6), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((18, 22, w + 2, h - 14), radius=28, fill=color + (240,), outline=(0, 0, 0, 255), width=6)
    im.alpha_composite(Image.fromarray(t), (10, 0))
    return np.array(im)


def over(dst, rgba, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.01 or rgba is None: return
    if abs(scale - 1) > 0.01: rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(dst.shape[1], x0 + w), min(dst.shape[0], y0 + h)
    if xa >= xb or ya >= yb: return
    s = rgba[ya - y0:yb - y0, xa - x0:xb - x0]; a = s[:, :, 3:4].astype(np.float32) / 255 * alpha
    dst[ya:yb, xa:xb] = (dst[ya:yb, xa:xb] * (1 - a) + s[:, :, 2::-1] * a).astype(np.uint8)


def pop(t, t0, d=0.16):
    if t < t0: return 0, 1
    u = min(1, (t - t0) / d); return u, 1 + 0.3 * (1 - u) ** 2


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


# ---------------- fuentes de video ----------------
class Clip:
    """Cuadros del src a 60 fps reales (memmap BGR), con color bt709 bien leído. Acepta imágenes fijas (jpg/png)."""
    FPS = 60

    def __init__(self, path, work, t0, t1, eq):
        if path.lower().endswith(('.jpg', '.png')):
            self.fr = [cv2.imread(path)]; self.h, self.w = self.fr[0].shape[:2]; return
        out = os.path.join(work, hashlib.md5(f'{path}{t0}{t1}{eq}'.encode()).hexdigest()[:12] + '.raw')
        w, h = map(int, sh(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path]).stdout.strip().strip(',').split(',')[:2])
        if 'rotation=' in sh(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream_side_data=rotation', '-of', 'compact', path]).stdout: w, h = h, w
        if not os.path.exists(out):
            sh(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0 + 0.2:.3f}', '-i', path, '-an', '-vf',
                f'fps={self.FPS},scale=in_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=gbrp,{eq},unsharp=3:3:0.35', '-pix_fmt', 'bgr24', '-f', 'rawvideo', out])
        n = os.path.getsize(out) // (w * h * 3)
        self.fr = np.memmap(out, np.uint8, 'r', shape=(n, h, w, 3)); self.h, self.w = h, w

    def at(self, t): return np.asarray(self.fr[min(max(int(round(t * self.FPS)), 0), len(self.fr) - 1)])


# color "más vivo sin sobresaturar" (Diego 21/12): vibrance (sube solo lo apagado) + medios más luminosos
VIVO = "vibrance=intensity=0.3,curves=all='0/0 0.25/0.27 0.5/0.56 0.75/0.82 1/1'"


def sr_crop(fr, cx, cy, h, outw, outh):
    global _SR
    if _SR is None:
        _SR = cv2.dnn_superres.DnnSuperResImpl_create(); _SR.readModel(SRM); _SR.setModel('fsrcnn', 4)
    FH, FW = fr.shape[:2]; asp = outw / outh
    h = min(h, FH, FW / asp); w = h * asp
    cx = min(max(cx, w / 2), FW - w / 2); cy = min(max(cy, h / 2), FH - h / 2)
    x0, y0 = int(cx - w / 2), int(cy - h / 2); x1, y1 = min(FW, int(math.ceil(cx + w / 2)) + 1), min(FH, int(math.ceil(cy + h / 2)) + 1)
    up = _SR.upsample(fr[y0:y1, x0:x1]); s = up.shape[1] / (x1 - x0)
    ox, oy = (cx - w / 2 - x0) * s, (cy - h / 2 - y0) * s; k = outw / (w * s)
    out = cv2.warpAffine(up, np.float32([[k, 0, -ox * k], [0, k, -oy * k]]), (outw, outh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    bl = cv2.GaussianBlur(out, (0, 0), 1.5)
    return cv2.addWeighted(out, 1.3, bl, -0.3, 0)


def blur_bg(fr):
    sm = cv2.resize(fr, (64, 64 * fr.shape[0] // fr.shape[1] or 1), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), 2.5); hh, ww = sm.shape[:2]; cw = int(hh * W / H)
    sm = sm[:, max(0, (ww - cw) // 2):(ww - cw) // 2 + cw]
    return (cv2.resize(sm, (W, H), interpolation=cv2.INTER_CUBIC) * 0.45).astype(np.uint8)


# ---------------- sfx ----------------
def whoosh(sr=48000, d=0.45):
    n = int(sr * d); x = np.random.default_rng(3).standard_normal(n)
    env = np.sin(np.linspace(0, math.pi, n)) ** 2
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / sr)
    X *= np.exp(-((f - 1800) / 1500) ** 2) + 0.3 * np.exp(-((f - 400) / 300) ** 2)
    y = np.fft.irfft(X, n) * env; return y / np.abs(y).max() * 0.35


def pop_sfx(sr=48000):
    t = np.arange(int(sr * 0.12)) / sr
    return np.sin(2 * np.pi * (900 - 3000 * t) * t) * np.exp(-t * 40) * 0.3


# ---------------- render ----------------
class Video:
    def __init__(self, cfg, work):
        self.c = cfg; self.work = work; os.makedirs(work, exist_ok=True)
        self.voz = prep_audio(cfg['audio'], work, cfg.get('max_pause', 0.3), db=cfg.get('db', -38), tempo=cfg.get('tempo', 1.3), tal_cual=cfg.get('tal_cual', False))
        self.D = dur(self.voz)
        if cfg.get('words'):  # [(t0, palabra)] por frase, sacado de Whisper (motor/transcribir.py)
            fl = [(t, w, k) for k, ws in enumerate(cfg['words']) for t, w in ws]
            self.words = [[t, fl[i + 1][0] if i + 1 < len(fl) else self.D, w, k] for i, (t, w, k) in enumerate(fl)]
            self.bounds = [0.0] + [max(0, ws[0][0] - 0.05) for ws in cfg['words'][1:]] + [self.D]
        else: self.words, self.bounds = align(self.voz, cfg['script'], anchors=cfg.get('anchors'))
        json.dump({'words': self.words, 'bounds': self.bounds, 'D': self.D}, open(os.path.join(work, 'align.json'), 'w'), ensure_ascii=False, indent=0)
        self.kw = {k.lower() for k in cfg.get('keywords', [])}
        # resolver shots: t en segundos absolutos o ('s', k, frac) relativo a frase k
        self.shots = []
        for s in cfg['shots']:
            t0, t1 = self.T(s['t0']), min(self.T(s['t1']), self.D)
            sp = s.get('speed', 1.0)
            clip = Clip(s['src'], work, s.get('s0', 0), s.get('s0', 0) + (t1 - t0) * sp + 0.05, s.get('eq', cfg.get('eq', VIVO)))
            self.shots.append(dict(s, t0=t0, t1=t1, clip=clip, speed=sp))
        self.shots.sort(key=lambda s: s['t0'])
        self.cuts = [s['t0'] for s in self.shots[1:]]
        self.pills = [dict(p, t0=self.T(p['t0']), t1=self.T(p['t1']), img=pill_rgba(p['text'], tuple(p.get('color', (230, 60, 40))), p.get('size', 62))) for p in cfg.get('pills', [])]
        self.stk = []
        for s in cfg.get('stickers', []):
            im = Image.open(os.path.join(ROOT, s['path'])).convert('RGBA'); k = s.get('h', 420) / im.height
            im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
            if s.get('frame'):
                fr_ = Image.new('RGBA', (im.width + 16, im.height + 16), (255, 255, 255, 255)); fr_.alpha_composite(im, (8, 8)); im = fr_
            self.stk.append(dict(s, t0=self.T(s['t0']), t1=self.T(s['t1']), img=np.array(im)))
        self.title = text_rgba('CLASH OF CLANS', 118, (255, 214, 70), sw=11, glow=(255, 140, 0, 160))
        self.sub_cache = {}
        # subtítulos en bloques de 2-3 palabras (sin cruzar frases)
        self.chunks, cur = [], []
        for w in self.words:
            if cur and (cur[-1][3] != w[3] or len(cur) >= 3 or sum(len(x[2]) for x in cur) + len(w[2]) > 17 or cur[-1][2][-1] in ',.?!…:'):
                self.chunks.append(cur); cur = []
            cur.append(w)
        if cur: self.chunks.append(cur)

    def T(self, v):
        if isinstance(v, (int, float)): return float(v)
        _, k, fr = v; a, b = self.bounds[k], self.bounds[k + 1]; return a + (b - a) * fr

    def sub(self, t):
        ch = None
        for c in self.chunks:
            if c[0][0] - 0.05 <= t: ch = c
        if ch is None or t > ch[-1][1] + 0.6: return None, 0
        key = id(ch)
        if key not in self.sub_cache:
            ws = [re.sub(r'[“”"]', '', w[2]) for w in ch]; lines = [ws] if len(' '.join(ws)) <= 11 or len(ws) == 1 else [ws[:-1], ws[-1:]] if len(ws) == 2 else [ws[:2], ws[2:]]
            f = ImageFont.truetype(FONT, 104); ims = []
            for ln in lines:
                parts = [text_rgba(w.upper(), 104, (255, 222, 40) if re.sub(r'[^\wáéíóúñ]', '', w.lower()) in self.kw else (255, 255, 255), sw=11) for w in ln]
                hh = max(p.shape[0] for p in parts); row = np.zeros((hh, sum(p.shape[1] for p in parts) - 50 * (len(parts) - 1), 4), np.uint8); x = 0
                for p in parts:
                    reg = row[:p.shape[0], x:x + p.shape[1]]; a = p[:, :, 3:4] > reg[:, :, 3:4]
                    row[:p.shape[0], x:x + p.shape[1]] = np.where(a, p, reg); x += p.shape[1] - 50
                ims.append(row)
            ww = max(i.shape[1] for i in ims); hh = sum(i.shape[0] - 40 for i in ims) + 40
            img = np.zeros((hh, ww, 4), np.uint8); y = 0
            for i in ims:
                x = (ww - i.shape[1]) // 2; img[y:y + i.shape[0], x:x + i.shape[1]] = np.maximum(img[y:y + i.shape[0], x:x + i.shape[1]], i); y += i.shape[0] - 40
            if img.shape[1] > 1000: img = cv2.resize(img, None, fx=1000 / img.shape[1], fy=1000 / img.shape[1])
            self.sub_cache[key] = img
        return self.sub_cache[key], ch[0][0]

    def frame(self, i):
        t = i / FPS
        sh_ = [s for s in self.shots if s['t0'] <= t] or self.shots[:1]; s = sh_[-1]
        u = (t - s['t0']) / max(0.01, s['t1'] - s['t0']); fr = s['clip'].at((t - s['t0']) * s['speed'])
        for x0, y0, x1, y1 in s.get('blur', []):  # tapar nombres de otros jugadores (px del src, toma quieta)
            fr = np.array(fr)
            fr[y0:y1, x0:x1] = cv2.GaussianBlur(fr[y0:y1, x0:x1], (0, 0), 9)
        # golpe de zoom al entrar a la toma
        kick = 0.07 * math.exp(-(t - s['t0']) / 0.12) if t >= s['t0'] else 0
        if s.get('mode', 'full') == 'full':
            a, b = s['a'], s.get('b', s['a']); e = ease(u)
            cx, cy, h = (a[k] + (b[k] - a[k]) * e for k in range(3))
            out = sr_crop(fr, cx, cy, h * (1 - kick), W, H)
        else:
            out = blur_bg(fr); z = s.get('z0', 1.0) + (s.get('z1', 1.12) - s.get('z0', 1.0)) * ease(u)
            z *= (1 + kick); fh, fw = fr.shape[:2]; tw = int(W * 0.96 * z); th = int(tw * fh / fw)
            fc = s.get('focus', (0.5, 0.5))
            k_ = W * 0.96 * z / fw; fy = s.get('focus_y', 0.5)
            x0 = W / 2 - fw * k_ / 2 - (fc[0] - 0.5) * (fw * k_ - W * 0.96); y0 = s.get('cy', 800) - fh * k_ * fy
            M = np.float32([[k_, 0, x0], [0, k_, y0]])  # subpixel: el zoom no tiembla
            xa, ya, xb, yb = max(0, int(x0)), max(0, int(y0)), min(W, int(x0 + fw * k_)), min(H, int(y0 + fh * k_))
            img = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            bl = cv2.GaussianBlur(img, (0, 0), 1.4); img = cv2.addWeighted(img, 1.35, bl, -0.35, 0)
            out[ya:yb, xa:xb] = img[ya:yb, xa:xb]
            cv2.rectangle(out, (xa, ya), (xb - 1, yb - 1), (255, 255, 255), 5)
        # flash en cortes
        for c in self.cuts:
            d = t - c
            if 0 <= d < 0.18: out = cv2.addWeighted(out, 1 - 0.55 * (1 - d / 0.18), np.full_like(out, 255), 0.55 * (1 - d / 0.18), 0)
        if t < 2.6:
            uu, sc = pop(t, 0.1); a_ = uu if t < 2.3 else (2.6 - t) / 0.3
            over(out, self.title, W / 2, 300, sc, a_)
        for st in self.stk:
            if st['t0'] <= t < st['t1']:
                uu, sc = pop(t, st['t0'], 0.2); a_ = uu if t < st['t1'] - 0.2 else (st['t1'] - t) / 0.2
                over(out, st['img'], st.get('x', 540), st.get('y', 700) + 8 * math.sin(t * 3), sc, a_)
        for p in self.pills:
            if p['t0'] <= t < p['t1']:
                uu, sc = pop(t, p['t0']); a_ = uu if t < p['t1'] - 0.15 else (p['t1'] - t) / 0.15
                over(out, p['img'], W / 2, p.get('y', 420), sc, a_)
        img, t0 = self.sub(t)
        if img is not None:
            uu, sc = pop(t, t0, 0.1); over(out, img, W / 2, self.c.get('sub_y', 1290), sc, uu)
        if t > self.D - 0.35: out = (out * max(0, (self.D - t) / 0.35)).astype(np.uint8)
        return out

    def audio_mix(self):
        sr = 48000
        import wave
        w = wave.open(self.voz); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        mix = v.copy(); g = self.c.get('sfx', 1.0); wh = whoosh() * g; pp = pop_sfx() * g
        for c in self.cuts:
            k = int((c - 0.2) * sr)
            if k >= 0: mix[k:k + len(wh)] += wh[:len(mix[k:k + len(wh)])]
        for p in self.pills + self.stk:
            k = int(p['t0'] * sr); mix[k:k + len(pp)] += pp[:len(mix[k:k + len(pp)])]
        mix = np.clip(mix, -1, 1); out = os.path.join(self.work, 'mix.wav')
        wo = wave.open(out, 'wb'); wo.setnchannels(1); wo.setsampwidth(2); wo.setframerate(sr); wo.writeframes((mix * 32767).astype(np.int16).tobytes()); wo.close()
        return out

    def preview(self, d, times=None):
        os.makedirs(d, exist_ok=True)
        times = times or [s['t0'] + 0.4 for s in self.shots] + [self.D - 1]
        ims = [cv2.resize(self.frame(int(t * FPS)), (270, 480)) for t in times]
        for im, t in zip(ims, times): cv2.putText(im, f'{t:.1f}', (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        rows = [np.hstack(ims[k:k + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[k:k + 6]))) for k in range(0, len(ims), 6)]
        cv2.imwrite(os.path.join(d, 'hoja.jpg'), np.vstack(rows))

    def build(self, out):
        mix = self.audio_mix(); n = int(self.D * FPS)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '16M', '-bufsize', '32M',
                              '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                              '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(self.frame(i).tobytes())
            if i % 600 == 0: print(i, n, flush=True)
        p.stdin.close(); p.wait()


def main(cfg, work):
    v = Video(cfg, work)
    if sys.argv[1] == 'preview': v.preview(sys.argv[2])
    elif sys.argv[1] == 'align': print(json.dumps(v.words, ensure_ascii=False))
    else: v.build(sys.argv[2])
