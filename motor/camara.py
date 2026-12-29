"""Motor de edición para videos CON CÁMARA de Diego (desde el 16/12/2026).

Diego graba hablando a cámara (frontal, vertical). Este motor:
  1. Corta los silencios (ffmpeg silencedetect) + cortes manuales (`cuts=[(ini, fin), ...]` en segundos del crudo).
  2. Mejora la imagen (denoise, escala a 1080x1920 lanczos, nitidez, contraste/saturación) y limpia el audio
     (pasa-altos, reducción de ruido FFT, compresor, normalización).
  3. Zooms dinámicos con keyframes: cambia el encuadre en cada corte y hace "punch-in" en palabras clave (`punch`).
  4. Subtítulos palabra por palabra (transcripción con faster-whisper; `fix` corrige palabras).
  5. Gráficos y B-roll del estilo de siempre (solo imágenes de capturas/): `events` con tiempos del CRUDO.
  6. "CLASH OF CLANS" grande al inicio. SIN música (pedido de Diego 16/12): solo efectos en transiciones
     (`transitions=[t...]`: whoosh + flash + golpe de zoom, donde quede bien, no en cada corte) y al aparecer textos.
  7. Voz más grave y cálida (rubberband pitch 0.94 + realce de graves). No tapar la cara: textos arriba (y≈250),
     stickers/tarjetas chicas abajo a los costados (y≈1200-1300), subtítulos abajo (y=1560).

Eventos (t0, t1 en segundos del crudo):
  dict(t0, t1, kind="pill", text="...", color=(r,g,b), y=300, size=60)          -> cartel arriba
  dict(t0, t1, kind="sticker", path="capturas/kit_creador/x.png", x=860, y=1500, h=380, flip=False)
  dict(t0, t1, kind="card", path="capturas/x.jpg", y=520, w=900)                 -> tarjeta con marco
  dict(t0, t1, kind="full", path="capturas/x.jpg", ci=1)                         -> B-roll a pantalla completa
  dict(t0, t1, kind="plain", path="capturas/x_1080x1920.jpg", zoom=0.05)        -> B-roll propio ya armado, sin tinte
  dict(t0, t1, kind="big", lines=[("TEXTO","y"),...], y=420, sizes=(110,130))  -> texto grande
  dict(t0, t1, kind="versus", title="...", left=("A","1"), right=("B","2"))
  dict(t0, t1, kind="icon", icon="chat", x=540, y=300, size=200)
Uso: python episodios/X.py preview DIR [t1 t2 ...]  |  python episodios/X.py build publicados/X.mp4
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clash_engine as E
from clash_engine import W, H, FPS, WHITE, YELLOW, RED, GREEN, text_img, fit, pill, paste, back, ease_out, icon

ROOT = os.path.dirname(HERE)
WMODEL = os.environ.get("WHISPER_MODEL", os.path.join(ROOT, ".cache", "whisper-small-ct2"))


def sh(cmd): return subprocess.run(cmd, check=True, capture_output=True, text=True)


def silences(src, db=-35, d=0.3):
    r = subprocess.run(["ffmpeg", "-i", src, "-af", f"silencedetect=n={db}dB:d={d}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def duration(src):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).stdout)


class CamEpisode:
    def __init__(self, src, events=(), cuts=(), fix=None, fix_phrases=None, punch=(), title="", kicker="", start=None, end=None,
                 pad=0.09, min_sil=0.32, min_keep=0.4, music_gain=0.0, seed=7, transitions=(), voice_pitch=0.94, sub_y=1560,
                 script=None, zoom_base=1.0, face_y=0.40, face_x=0.5, tag=False, looks=None, sil_db=-35, img_eq=None, voice_light=False, fps=None, voice_af=None, detect=None):
        self.src = src if os.path.isabs(src) else os.path.join(ROOT, src)
        self.events = list(events); self.fix = fix or {}; self.fix_phrases = fix_phrases or {}; self.punch = list(punch)
        self.title, self.kicker = title, kicker
        self.music_gain, self.seed = music_gain, seed
        self.transitions, self.voice_pitch, self.sub_y = list(transitions), voice_pitch, sub_y
        # script: texto leído (si no hay transcripción, los subtítulos se alinean al habla)
        # zoom_base/face_y: encuadre base (gran angular 0.5x -> zoom_base≈1.25, face_y≈0.33)
        # looks: {índice de segmento: "bw"|"teal"|"warm"|"pop"} filtros de color por tramo
        self.script, self.zoom_base, self.face_y, self.looks = script, zoom_base, face_y, dict(looks or {})
        self.face_x, self.tag = face_x, tag
        self.img_eq = img_eq or "eq=contrast=1.06:saturation=1.12:brightness=0.015"
        self.voice_light = voice_light
        # fps: cuadros por segundo de salida (60 desde el 18/12); voice_af: cadena de audio propia (ruido fuerte, ej. aire del auto)
        self.fps, self.voice_af = fps or FPS, voice_af
        dur = duration(self.src)
        rem = [(s, e if e is not None else dur) for s, e in silences(self._detect_src(detect, voice_af), db=sil_db, d=min_sil)]
        rem = [(s + pad if s > 0.01 else 0.0, e - pad if e < dur - 0.01 else dur) for s, e in rem]
        rem += list(cuts)
        if start: rem.append((0.0, start))
        if end: rem.append((end, dur))
        rem = sorted((s, e) for s, e in rem if e - s > 0.04)
        keep, t = [], 0.0
        for s, e in rem:
            if s > t: keep.append((t, s))
            t = max(t, e)
        if t < dur: keep.append((t, dur))
        self.keep = [(a, b) for a, b in keep if b - a > min_keep]
        self.total = sum(b - a for a, b in self.keep)
        self.work = os.path.join(ROOT, ".cache", "cam_" + os.path.splitext(os.path.basename(self.src))[0])
        os.makedirs(self.work, exist_ok=True)

    def _detect_src(self, detect, voice_af):
        """detect=True: buscar silencios sobre el audio ya limpio (sirve cuando hay ruido de fondo fuerte)."""
        if not detect: return self.src
        work = os.path.join(ROOT, ".cache", "cam_" + os.path.splitext(os.path.basename(self.src))[0]); os.makedirs(work, exist_ok=True)
        out = os.path.join(work, "detect.wav")
        if not os.path.exists(out):
            af = (voice_af or "highpass=f=90,afftdn=nr=24:nf=-40:tn=1").format(pitch=1.0)
            sh(["ffmpeg", "-y", "-loglevel", "error", "-i", self.src, "-vn", "-ac", "1", "-af", af, "-ar", "44100", out])
        return out

    # ---- tiempo crudo -> tiempo editado ----
    def tmap(self, t):
        acc = 0.0
        for a, b in self.keep:
            if t < a: return acc
            if t <= b: return acc + (t - a)
            acc += b - a
        return acc

    # ---- paso 1: cortar + limpiar ----
    def prep(self):
        vid, wav = os.path.join(self.work, "clean.mp4"), os.path.join(self.work, "clean.wav")
        sig = json.dumps([self.keep, self.voice_pitch, self.img_eq, self.voice_light, self.fps, self.voice_af])
        stamp = os.path.join(self.work, "keep.json")
        if os.path.exists(vid) and os.path.exists(stamp) and open(stamp).read() == sig: return vid, wav
        lst = os.path.join(self.work, "list.txt"); segs = []
        for i, (a, b) in enumerate(self.keep):
            f = os.path.join(self.work, f"seg{i:02d}.mkv"); segs.append(f)
            sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-i", self.src, "-t", f"{b - a:.3f}",
                "-vf", "hqdn3d=1.5:1.5:6:6,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
                       "unsharp=5:5:0.75:5:5:0," + self.img_eq + f",fps={self.fps}",
                "-af", f"aresample=44100,afade=t=in:d=0.012,afade=t=out:st={max(0, b - a - 0.012):.3f}:d=0.012",
                "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f])
        open(lst, "w").write("".join(f"file '{f}'\n" for f in segs))
        cat = os.path.join(self.work, "cat.mkv")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", cat, "-map", "0:v", "-c", "copy", vid,
            "-map", "0:a", "-ac", "1", "-af",
            (self.voice_af.format(pitch=self.voice_pitch) + ",aresample=44100") if self.voice_af else
            (f"highpass=f=70,afftdn=nr=8:nf=-38:tn=1,rubberband=pitch={self.voice_pitch}:formant=shifted,lowshelf=f=160:g=2,"
             "alimiter=limit=0.89:attack=3:release=60,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100") if self.voice_light else
            (f"highpass=f=75,lowpass=f=12000,afftdn=nr=14:nf=-32:tn=1,"
            f"rubberband=pitch={self.voice_pitch}:formant=shifted,lowshelf=f=160:g=4,equalizer=f=3500:t=o:w=1.5:g=-3,"
            "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100"), wav])
        open(stamp, "w").write(sig)
        return vid, wav

    # ---- paso 2: transcripción (palabras con tiempos del crudo) ----
    def words(self):
        cache = os.path.join(self.work, "words.json")
        if os.path.exists(cache): ws = json.load(open(cache))
        elif self.script is not None:
            ws = self.align_script() if self.script.strip() else []; json.dump(ws, open(cache, "w"), ensure_ascii=False)
        else:
            from faster_whisper import WhisperModel
            a16 = os.path.join(self.work, "a16.wav")
            sh(["ffmpeg", "-y", "-loglevel", "error", "-i", self.src, "-vn", "-ac", "1", "-ar", "16000", a16])
            w = wave.open(a16); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            m = WhisperModel(WMODEL, device="cpu", compute_type="int8")
            segs, _ = m.transcribe(a, language="es", word_timestamps=True)
            ws = [[x.start, x.end, x.word.strip()] for s in segs for x in s.words]
            json.dump(ws, open(cache, "w"), ensure_ascii=False)
        out = []
        for s, e, t in ws:
            t = t.strip()
            # descartar palabras que caen enteras en un corte
            ns, ne = self.tmap(s), self.tmap(e)
            if ne - ns < 0.005: continue
            k = t.lower().strip(",.¿?¡!")
            t = self.fix.get(k, t) if k in self.fix else t
            if t: out.append([ns, ne, t])
        low = [re.sub(r"[^\wáéíóúñ]", "", w_[2].lower()) for w_ in out]
        for src, dst in self.fix_phrases.items():
            a_, b_ = src.split(), dst.split()
            for i in range(len(low) - len(a_) + 1):
                if low[i:i + len(a_)] == a_:
                    for j, wd in enumerate(b_): out[i + j][2] = wd
        # si whisper estira una palabra sobre un silencio, acortarla
        for i, w_ in enumerate(out):
            w_[1] = min(w_[1], w_[0] + 0.75, out[i + 1][0] if i + 1 < len(out) else w_[1])
            w_[0] = max(w_[0], w_[1] - 0.75)
        return out

    def align_script(self):
        """Sin modelo de transcripción: reparte las palabras del guion sobre los tramos con voz (tiempo del crudo),
        en proporción a su largo. Los cortes entre tramos coinciden con pausas, así que cada frase queda cerca."""
        words = self.script.split(); wts = [len(w_) + 1.5 for w_ in words]; tot = sum(wts)
        T = self.total; out = []; acc = 0.0
        def raw_of(te):
            a_acc = 0.0
            for a, b in self.keep:
                if te <= a_acc + (b - a) + 1e-6: return a + (te - a_acc)
                a_acc += b - a
            return self.keep[-1][1]
        for w_, wt in zip(words, wts):
            d = T * wt / tot; out.append([raw_of(acc + 0.01), raw_of(acc + d - 0.01), w_]); acc += d
        return out

    # ---- subtítulos en bloques de 2-4 palabras ----
    def chunks(self, ws):
        ch, cur = [], []
        for w_ in ws:
            cur.append(w_)
            end = w_[2].endswith((",", ".", "?", "!")) or len(cur) >= 3 or sum(len(x[2]) for x in cur) > 16
            if end: ch.append(cur); cur = []
        if cur: ch.append(cur)
        return ch

    def sub_img(self, chunk, t):
        words = [re.sub(r"[,.]$", "", w_[2]).upper() for w_ in chunk]
        ims = []
        for k, ((s, e, _), wd) in enumerate(zip(chunk, words)):
            nxt = chunk[k + 1][0] if k + 1 < len(chunk) else e + 0.3
            on = (s - 0.03 <= t < nxt - 0.03) or (k == 0 and t < s)
            ims.append(text_img(wd, 92, fill=YELLOW if on else WHITE, stroke=11))
        tw = sum(i.width for i in ims) - 10 * (len(ims) - 1)
        if tw > 1000:
            sc = 1000 / tw; ims = [i.resize((int(i.width * sc), int(i.height * sc))) for i in ims]
        hh = max(i.height for i in ims); row = Image.new("RGBA", (sum(i.width for i in ims), hh), (0, 0, 0, 0)); x = 0
        for i in ims: row.alpha_composite(i, (x, hh - i.height)); x += i.width - 10
        return row

    # ---- encuadre (zoom keyframes) ----
    def zoom_at(self, t, seg_starts):
        k = max(i for i, s in enumerate(seg_starts) if s <= t + 1e-6)
        levels = [self.zoom_base * l for l in (1.00, 1.16, 1.07, 1.26, 1.10, 1.20)]
        z_prev, z = levels[(k - 1) % len(levels)] if k else 1.0, levels[k % len(levels)]
        e = ease_out((t - seg_starts[k]) / 0.22); zz = z_prev + (z - z_prev) * e
        for p in self.punch:
            pt = self.tmap(p)
            if pt - 0.05 <= t <= pt + 0.9: zz += 0.12 * math.sin(math.pi * min(1, (t - pt + 0.05) / 0.95))
        for tr in self.transitions:
            d = t - self.tmap(tr)
            if 0 <= d < 0.3: zz += 0.18 * (1 - ease_out(d / 0.3))
        return zz + 0.012 * math.sin(t * 0.8)

    def look(self, img, t, seg_starts):
        if not self.looks: return img
        k = max(i for i, s_ in enumerate(seg_starts) if s_ <= t + 1e-6); lk = self.looks.get(k)
        if not lk: return img
        a = np.asarray(img.convert("RGB")).astype(np.int16)
        if lk == "bw":
            g = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11); g = np.clip((g - 128) * 1.35 + 128, 0, 255)
            a = np.repeat(g[..., None], 3, axis=2)
        elif lk == "teal":
            a = a + np.array([-18, 6, 26]); a[..., 0] = a[..., 0] + (a[..., 0] > 140) * 22
        elif lk == "warm":
            a = a + np.array([26, 8, -22])
        elif lk == "pop":
            m = a.mean(axis=2, keepdims=True); a = m + (a - m) * 1.55
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

    def cam_frame(self, raw, t, seg_starts):
        z = self.zoom_at(t, seg_starts)
        img = Image.fromarray(raw)
        if z > 1.001:
            cw, ch = W / z, H / z; cx, cy = W * self.face_x, H * self.face_y
            x0 = min(max(0, cx - cw / 2), W - cw); y0 = min(max(0, cy - ch / 2), H - ch)
            img = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
        return img.convert("RGBA")

    # ---- gráficos ----
    def draw_events(self, canvas, t):
        for ev in self.events:
            t0, t1 = self.tmap(ev["t0"]), self.tmap(ev["t1"])
            if not (t0 <= t < t1): continue
            lt = t - t0; out = 1 - ease_out((t - (t1 - 0.18)) / 0.18) if t > t1 - 0.18 else 1.0
            k = ev["kind"]
            if k == "full":
                bg = E.cap_background(ev["path"], ev.get("ci", 1), t, lt)
                bg.putalpha(int(255 * min(1, lt / 0.12) * out)); canvas.alpha_composite(bg)
            elif k == "plain":
                # B-roll propio ya armado (1080x1920): entra con zoom suave, sin desenfoque ni tinte
                if not hasattr(self, "_plain"): self._plain = {}
                if ev["path"] not in self._plain:
                    self._plain[ev["path"]] = Image.open(os.path.join(ROOT, ev["path"])).convert("RGB").resize((W, H), Image.LANCZOS)
                im = self._plain[ev["path"]]; z = 1.0 + ev.get("zoom", 0.05) * min(lt, 4) / 4
                cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, (H - ch) // 2
                im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR).convert("RGBA")
                im.putalpha(int(255 * min(1, lt / 0.12) * out)); canvas.alpha_composite(im)
            elif k == "card":
                paste(canvas, E.cap_card(ev["path"], ev.get("w", 900)), ev.get("x", W / 2), ev.get("y", 560),
                      back(lt / 0.35) * out * (1 + 0.03 * min(lt, 3) / 3), rot=ev.get("rot", -2))
            elif k == "sticker":
                st = E.cap_sticker(ev["path"], ev.get("h", 380), 900, ev.get("flip", False))
                paste(canvas, st, ev.get("x", 860), ev.get("y", 1500) + 14 * math.sin(lt * 3), back(lt / 0.35) * out)
            elif k == "pill":
                paste(canvas, pill(ev["text"], ev.get("color", (214, 48, 32)), ev.get("size", 60)), W / 2, ev.get("y", 300),
                      back(lt / 0.3) * out * (1 + 0.03 * math.sin(lt * 6)))
            elif k == "big":
                E.lines_stack(canvas, ev["lines"], lt, ev.get("y", 420), sizes=ev.get("sizes", (110, 130)), out=out, start=0.0)
            elif k == "icon":
                paste(canvas, icon(ev["icon"], ev.get("size", 200)), ev.get("x", 540), ev.get("y", 300), back(lt / 0.35) * out,
                      rot=6 * math.sin(lt * 8))
            elif k == "versus":
                sc = dict(type="versus", title=ev["title"], left=ev["left"], right=ev["right"])
                tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); E.draw_scene(tmp, sc, lt, 1)
                if out < 1: tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * out)))
                canvas.alpha_composite(tmp)

    def intro(self, canvas, t):
        if t > 2.2: return
        out = 1 - ease_out((t - 1.95) / 0.25) if t > 1.95 else 1.0
        big = pill("CLASH OF CLANS", (214, 140, 0), 100, WHITE)
        paste(canvas, big, W / 2, 250, back(t / 0.35, 3) * out * (1 + 0.03 * math.sin(t * 7)), rot=-2)
        if self.kicker:
            paste(canvas, pill(self.kicker, (140, 60, 220), 58), W / 2, 400, back((t - 0.25) / 0.3) * out)

    def frame_at(self, raw, t, ws_chunks, seg_starts, full_on):
        canvas = self.look(self.cam_frame(raw, t, seg_starts), t, seg_starts)
        # viñeta suave
        canvas.alpha_composite(self._vign)
        for tr in self.transitions:
            d = t - self.tmap(tr)
            if 0 <= d < 0.22:
                fl = Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - d / 0.22)))); canvas.alpha_composite(fl)
        self.draw_events(canvas, t)
        if self.tag and t > 2.2:
            if not hasattr(self, "_tag"): self._tag = pill("CLASH OF CLANS", (214, 140, 0), 44, WHITE)
            paste(canvas, self._tag, W / 2, 190, 1.0)
        self.intro(canvas, t)
        # subtítulo
        for ch in ws_chunks:
            if ch[0][0] - 0.05 <= t < max(ch[-1][1] + 0.12, ch[0][0] + 0.4):
                im = self.sub_img(ch, t); y = self.sub_y
                paste(canvas, im, W / 2, y, back((t - ch[0][0] + 0.05) / 0.16, 2) ); break
        # barra de progreso
        d = ImageDraw.Draw(canvas); d.rounded_rectangle((60, 110, W - 60, 124), 7, fill=(0, 0, 0, 140))
        d.rounded_rectangle((60, 110, 60 + int((W - 120) * t / self.total), 124), 7, fill=(255, 255, 255, 235))
        return canvas.convert("RGB")

    def _setup(self):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((r - 0.75) * 180, 0, 110).astype(np.uint8)
        v = np.zeros((H, W, 4), np.uint8); v[..., 3] = a; self._vign = Image.fromarray(v, "RGBA")
        acc, seg_starts = 0.0, []
        for a_, b_ in self.keep: seg_starts.append(acc); acc += b_ - a_
        return seg_starts

    def frames(self, vid):
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", vid, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             stdout=subprocess.PIPE)
        while True:
            b = p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

    # ---- audio final: voz + música + efectos ----
    def audio(self, voice_wav, path):
        SR = 44100
        w = wave.open(voice_wav); vox = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        n = len(vox) + SR // 4; aud = np.zeros(n, np.float32); nr = np.random.default_rng(3)
        def add(sig, at, g):
            i = int(at * SR); m = min(len(sig), n - i)
            if i >= 0 and m > 0: aud[i:i + m] += sig[:m] * g
        def whoosh(dur=0.35):
            m = int(SR * dur); x = nr.standard_normal(m); y = np.convolve(x, np.ones(25) / 25, "same")
            return (y * np.sin(np.pi * np.linspace(0, 1, m)) ** 2 / (np.abs(y).max() + 1e-9)).astype(np.float32)
        def pop(f=750):
            m = int(SR * 0.12); tt = np.arange(m) / SR
            return (np.sin(2 * np.pi * np.cumsum(f * (1 + 1.2 * (1 - np.exp(-tt * 40)))) / SR) * np.exp(-tt * 35)).astype(np.float32)
        def boom():
            m = int(SR * 0.5); tt = np.arange(m) / SR
            return np.tanh(np.sin(2 * np.pi * np.cumsum(40 + 100 * np.exp(-tt * 9)) / SR) * np.exp(-tt * 6) * 2).astype(np.float32)
        add(boom(), 0.0, 0.5); add(pop(900), 0.1, 0.35)
        for ev in self.events:
            t0 = self.tmap(ev["t0"])
            if ev["kind"] in ("full", "card", "versus"): add(whoosh(), t0 - 0.15, 0.30)
            elif ev["kind"] in ("pill", "big", "sticker", "icon"): add(pop(650 + 60 * (len(ev.get("text", "x")) % 6)), t0 + 0.05, 0.45)
        for p in self.punch: add(boom(), self.tmap(p), 0.22)
        for tr in self.transitions: add(whoosh(0.4), self.tmap(tr) - 0.2, 0.55); add(boom(), self.tmap(tr), 0.35)
        talking = np.convolve((np.abs(vox) > 0.03).astype(np.float32), np.ones(int(SR * 0.3)) / (SR * 0.3), "same")
        duck = 1 - 0.65 * np.clip(talking * 3, 0, 1); duck = np.pad(duck, (0, n - len(duck)), constant_values=1)
        mix = aud * 0.9
        if self.music_gain > 0: mix = mix + E.make_music(n / SR, self.seed, SR)[:n] * self.music_gain * 2.2 * duck
        mix[:len(vox)] += vox * 1.0
        mix = np.tanh(mix * 1.05); mix = mix / (np.abs(mix).max() + 1e-9) * 0.89
        pcm = (np.repeat(mix[:, None], 2, axis=1) * 32767).astype(np.int16)
        with wave.open(path, "wb") as wf:
            wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())

    def build(self, out, preview_dir=None, times=None):
        vid, wav = self.prep(); ws = self.chunks(self.words()); seg = self._setup()
        full_on = None
        if preview_dir:
            os.makedirs(preview_dir, exist_ok=True)
            times = times or [0.5, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33]
            want = {int(t * self.fps): t for t in times}; ims = []
            for fi, raw in enumerate(self.frames(vid)):
                if fi in want:
                    im = self.frame_at(raw, fi / self.fps, ws, seg, full_on); im.save(os.path.join(preview_dir, f"t{want[fi]:05.1f}.png"))
                    ims.append(im.resize((270, 480)))
            sheet = Image.new("RGB", (270 * min(6, len(ims)), 480 * ((len(ims) + 5) // 6)))
            for i, im in enumerate(ims): sheet.paste(im, ((i % 6) * 270, (i // 6) * 480))
            sheet.save(os.path.join(preview_dir, "hoja.jpg")); print("preview", os.path.join(preview_dir, "hoja.jpg"), f"{self.total:.1f}s")
            print("\n".join(f"{c[0][0]:5.2f} " + " ".join(w_[2] for w_ in c) for c in ws))
            return
        aw = out + ".wav"; self.audio(wav, aw)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(self.fps), "-i", "-", "-i", aw, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                             stdin=subprocess.PIPE)
        for fi, raw in enumerate(self.frames(vid)):
            p.stdin.write(self.frame_at(raw, fi / self.fps, ws, seg, full_on).tobytes())
        p.stdin.close(); p.wait(); os.remove(aw); print("ok", out, f"{self.total:.1f}s")


def main(ep):
    a = sys.argv[1:]
    if a and a[0] == "preview": ep.build(None, preview_dir=a[1], times=[float(x) for x in a[2:]] or None)
    elif a and a[0] == "build": ep.build(a[1])
    else: print(__doc__)
