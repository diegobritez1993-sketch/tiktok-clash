"""Extra 30/12/2026 16:00: Diego presenta el ROSTER OFICIAL de Nova Stars Esports para 2027 (José, Sergio, Clash con Mister
(CEO), Víctor, Satoru, Vergil, Habibi y Candy G como manager). Crudo HORIZONTAL (captura de pantalla 1280x720 con su webcam a
la izquierda y el póster del roster al centro): crudos/2026-12-30_roster-nova-stars.mp4.
Pedido: vertical tipo clips, dinámico, cortar silencios, "jugar con los keyframes" entre cada parte, mejorar color, audio tal
cual (ya está bien), textos a mi cargo, sin límite de duración.
Armado: motor/camara.py (cortes de silencio, subtítulos con transcripción real, carteles, flashes/whoosh) con un encuadre propio:
3 planos que se animan con keyframes (ease) de uno a otro:
  split  = webcam grande arriba + póster abajo
  full   = póster entero + webcam chica arriba
  foco X = zoom al jugador que nombra (póster a pantalla completa) + webcam en recuadro
Teaser al "les presento": capturas/novastar/broll_roster_misterio.jpg (póster con siluetas que mandó Diego)."""
import os, sys, json, math
os.environ.setdefault("WHISPER_MODEL", "/tmp/whisper_small")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import camara as C
from camara import CamEpisode, main, sh
from clash_engine import W, H

SW, SH_ = 1280, 720
CAM = (54, 221, 352, 443)            # webcam en el crudo
ROS = (388, 0, 962, 720)             # póster en el crudo
CARD = dict(jose=(456, 290), sergio=(547, 290), mister=(635, 290), victor=(722, 290), satoru=(810, 290),
            candy=(897, 290), vergil=(600, 523), habibi=(745, 523))
N = "capturas/novastar/"


def card_src(k, w=260):
    cx, cy = CARD[k]; h = w * 16 / 9
    x0 = min(max(ROS[0], cx - w / 2), ROS[2] - w); y0 = min(max(ROS[1], cy - h / 2), ROS[3] - h)
    return (x0, y0, x0 + w, y0 + h)


def ros_dest(x, y, h):
    w = h * (ROS[2] - ROS[0]) / (ROS[3] - ROS[1]); return (x - w / 2, y, x + w / 2, y + h)


def cam_dest(x0, y0, w):
    h = w * (CAM[3] - CAM[1]) / (CAM[2] - CAM[0]); return (x0, y0, x0 + w, y0 + h)


# plano -> (src póster, dest póster, dest cam, y subtítulo)
def plano(m):
    if m == "split": return (ROS, ros_dest(540, 1065, 830), cam_dest(40, 160, 1000), 985)
    if m == "full": return (ROS, ros_dest(540, 400, 1355), cam_dest(330, 40, 420), 1815)
    return (card_src(m), (0, 0, W, H), cam_dest(30, 140, 400), 1720)


# (segundo del crudo, plano)
SHOTS = [(0, "split"), (11.0, "split"), (20.3, "full"), (21.4, "jose"), (29.3, "split"), (35.9, "jose"),
         (38.7, "sergio"), (44.9, "split"), (48.9, "mister"), (55.1, "split"), (58.4, "victor"), (68.6, "split"),
         (74.0, "satoru"), (79.0, "split"), (83.2, "satoru"), (85.6, "vergil"), (90.2, "split"), (93.0, "vergil"),
         (95.6, "habibi"), (103.2, "split"), (108.0, "full"), (118.3, "candy"), (127.3, "full")]
TRANS = [11.0, 20.3, 21.4, 38.7, 48.9, 58.4, 74.0, 85.6, 95.6, 108.0, 118.3, 127.3]
VIOLETA, ORO, ROJO = (140, 60, 220), (214, 140, 0), (214, 48, 32)


class RosterEp(CamEpisode):
    def prep(self):
        """Igual que el motor pero deja el cuadro horizontal original (1280x720) para armar el vertical a mano."""
        vid, wav = os.path.join(self.work, "clean.mp4"), os.path.join(self.work, "clean.wav")
        sig = json.dumps([self.keep, "h720", self.voice_af])
        stamp = os.path.join(self.work, "keep.json")
        if os.path.exists(vid) and os.path.exists(stamp) and open(stamp).read() == sig: return vid, wav
        segs = []
        for i, (a, b) in enumerate(self.keep):
            f = os.path.join(self.work, f"seg{i:02d}.mkv"); segs.append(f)
            sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-i", self.src, "-t", f"{b - a:.3f}",
                "-vf", "eq=contrast=1.05:saturation=1.08:brightness=0.01,fps=60",
                "-af", f"aresample=44100,afade=t=in:d=0.012,afade=t=out:st={max(0, b - a - 0.012):.3f}:d=0.012",
                "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f])
        lst = os.path.join(self.work, "list.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in segs))
        cat = os.path.join(self.work, "cat.mkv")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", cat, "-map", "0:v", "-c", "copy", vid,
            "-map", "0:a", "-ac", "1", "-af", "aresample=44100", wav])
        open(stamp, "w").write(sig)
        return vid, wav

    def frames(self, vid):
        import subprocess
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", vid, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             stdout=subprocess.PIPE)
        n = SW * SH_ * 3
        while True:
            b = p.stdout.read(n)
            if len(b) < n: break
            yield np.frombuffer(b, np.uint8).reshape(SH_, SW, 3)

    def _state(self, t):
        sh_ = [(self.tmap(a), m) for a, m in SHOTS]
        k = max(i for i, (a, _) in enumerate(sh_) if a <= t + 1e-6)
        cur = plano(sh_[k][1])
        if k == 0: return cur
        prev = plano(sh_[k - 1][1]); x = min(1, (t - sh_[k][0]) / 0.45)
        e = x * x * (3 - 2 * x); e = e * e * (3 - 2 * e)   # ease in-out bien marcado
        lerp = lambda A, B: tuple(a + (b - a) * e for a, b in zip(A, B))
        return (lerp(prev[0], cur[0]), lerp(prev[1], cur[1]), lerp(prev[2], cur[2]), prev[3] + (cur[3] - prev[3]) * e)

    def cam_frame(self, raw, t, seg_starts):
        if not hasattr(self, "_bg"):
            im = Image.open(os.path.join(C.ROOT, N, "roster_nova_stars.jpg")).convert("RGB").resize((W, H))
            self._bg = im.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.45)).convert("RGBA")
        src, rd, cd, suby = self._state(t)
        self.sub_y = int(suby)
        canvas = self._bg.copy()
        frame = Image.fromarray(raw)
        # respiración suave + golpe de zoom en cada transición
        z = 1 + 0.015 * math.sin(t * 0.9)
        for tr in self.transitions:
            d = t - self.tmap(tr)
            if 0 <= d < 0.3: z += 0.06 * (1 - d / 0.3)
        cx, cy, hw, hh = (src[0] + src[2]) / 2, (src[1] + src[3]) / 2, (src[2] - src[0]) / 2 / z, (src[3] - src[1]) / 2 / z
        dw, dh = int(rd[2] - rd[0]), int(rd[3] - rd[1])
        ros = frame.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).resize((dw, dh), Image.BICUBIC)
        canvas.paste(ros, (int(rd[0]), int(rd[1])))
        # webcam: más luz, nitidez, borde violeta y esquinas redondeadas
        cw, ch = int(cd[2] - cd[0]), int(cd[3] - cd[1])
        cam = np.asarray(frame.crop(CAM)).astype(np.float32)
        cam = np.clip((cam - 128) * 1.08 + 128 + 14, 0, 255); m = cam.mean(axis=2, keepdims=True); cam = np.clip(m + (cam - m) * 1.12, 0, 255)
        cam = Image.fromarray(cam.astype(np.uint8)).resize((cw, ch), Image.BICUBIC).filter(ImageFilter.UnsharpMask(2, 60, 2))
        b = max(6, cw // 110); r = max(18, cw // 22)
        frame_img = Image.new("RGBA", (cw + 2 * b, ch + 2 * b), (0, 0, 0, 0))
        ImageDraw.Draw(frame_img).rounded_rectangle((0, 0, cw + 2 * b - 1, ch + 2 * b - 1), r + b, fill=(170, 80, 255, 255))
        mask = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), r, fill=255)
        frame_img.paste(cam, (b, b), mask)
        sh_ = Image.new("RGBA", frame_img.size, (0, 0, 0, 0))
        canvas.alpha_composite(frame_img, (int(cd[0]) - b, int(cd[1]) - b))
        return canvas


EP = RosterEp("crudos/2026-12-30_roster-nova-stars.mp4", title="Roster oficial Nova Stars 2027", kicker="NOVA STARS ESPORTS",
    min_sil=0.25, pad=0.08, min_keep=0.3, fps=60, tag=False, voice_af="aresample=44100", sub_y=985,
    fix={"míster": "Mister", "míster.": "Mister.", "míster,": "Mister,", "20": "2027", "-27": "", "tiktok": "TikTok",
         "tiktok.": "TikTok.", "virgil": "Vergil", "virgil,": "Vergil,", "javibi": "Habibi", "javibi.": "Habibi.",
         "dimon": "Demon", "noastars": "Nova Stars", "ex": "es", "-paraguí,": "paraguayo,", "-paraguí": "paraguayo",
         "loretto": "Loreto", "loretto,": "Loreto,"},
    fix_phrases={"no bastar": "Nova Stars", "le saludo": "Les saluda"},
    transitions=TRANS)
EP.events = [
    dict(t0=3.0, t1=6.9, kind="pill", text="¡ES OFICIAL!", color=ROJO, y=830, size=70),
    # teaser: siluetas -> revelación con flash en "Nova Stars"
    dict(t0=7.45, t1=10.95, kind="plain", path=N + "broll_roster_misterio.jpg", zoom=0.06),
    dict(t0=7.6, t1=10.95, kind="pill", text="ROSTER OFICIAL", color=VIOLETA, y=1650, size=76),
    dict(t0=11.1, t1=16.3, kind="pill", text="TEMPORADA 2027", color=ORO, y=830, size=64),
    dict(t0=20.4, t1=21.35, kind="pill", text="¡ESTE ES EL ROSTER!", color=ROJO, y=360, size=56),
    dict(t0=21.6, t1=29.2, kind="pill", text="N.º 1 · JOSÉ", color=VIOLETA, y=1540, size=66),
    dict(t0=32.0, t1=35.8, kind="pill", text="MI MANO DERECHA", color=ORO, y=830, size=60),
    dict(t0=36.0, t1=38.6, kind="pill", text="JOSÉ · VENEZUELA", color=VIOLETA, y=1540, size=66),
    dict(t0=38.9, t1=44.8, kind="pill", text="SERGIO", color=VIOLETA, y=1540, size=70),
    dict(t0=45.0, t1=48.8, kind="pill", text="¡DE VUELTA A COMPETIR!", color=ORO, y=830, size=56),
    dict(t0=49.1, t1=55.0, kind="pill", text="CLASH CON MISTER · CEO", color=ORO, y=1540, size=60),
    dict(t0=58.6, t1=68.5, kind="pill", text="VÍCTOR", color=VIOLETA, y=1540, size=70),
    dict(t0=66.2, t1=68.5, kind="pill", text="SIEMPRE EN EL TOP LOCAL", color=ORO, y=1420, size=50),
    dict(t0=74.2, t1=78.9, kind="pill", text="SATORU · PERÚ", color=VIOLETA, y=1540, size=66),
    dict(t0=80.3, t1=83.1, kind="pill", text="¡UN CRACK!", color=ROJO, y=830, size=64),
    dict(t0=85.8, t1=90.1, kind="pill", text="VERGIL · MÉXICO", color=VIOLETA, y=1540, size=66),
    dict(t0=95.8, t1=103.1, kind="pill", text="HABIBI", color=VIOLETA, y=1540, size=70),
    dict(t0=98.1, t1=103.1, kind="pill", text="¡SE VIENE CON TODO!", color=ORO, y=1420, size=52),
    dict(t0=114.6, t1=118.2, kind="pill", text="OBJETIVO: GANAR", color=ROJO, y=360, size=58),
    dict(t0=118.5, t1=127.2, kind="pill", text="CANDY G · MANAGER", color=ORO, y=1540, size=62),
    dict(t0=127.4, t1=999, kind="pill", text="NOVA STARS ESPORTS", color=VIOLETA, y=360, size=60),
    dict(t0=128.2, t1=999, kind="pill", text="ROSTER OFICIAL 2027", color=ORO, y=1700, size=58),
]
if __name__ == "__main__":
    main(EP)
