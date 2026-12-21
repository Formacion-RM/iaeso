#!/usr/bin/env python3
"""Genera el vídeo 1 de la Semana 2 («Seis datos que cambian la actividad»).

Animación de texto + voz femenina pausada (Piper, es_ES-sharvard, hablante F) con
las plantillas de cabecera y créditos de ../../plantillas/.

Requisitos: ffmpeg, Pillow, numpy y un entorno con `piper-tts`:
    python3 -m venv /tmp/opencode/tts && /tmp/opencode/tts/bin/pip install piper-tts
Salida: video-1-seis-datos-que-cambian-la-actividad.mp4 y .srt en esta carpeta.
Uso: python3 generar_video1.py [--solo-audio] [--escena N]
"""
import hashlib, json, math, os, re, subprocess, sys, wave
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PLANT = REPO / "plantillas"
WORK = Path("/tmp/opencode/video2")
PIPER = Path(os.environ.get("PIPER_PY", "/tmp/opencode/tts/bin/python"))
VOICE = Path(os.environ.get("PIPER_VOICE", "/tmp/opencode/voices/es_ES-sharvard-medium.onnx"))
REF = REPO / "semana1/videos/video-1-presentate-una-vez.mp4"
OUT = HERE / "video-1-seis-datos-que-cambian-la-actividad"

W, H, FPS = 1920, 1080, 30
LEAD, TAIL = 0.7, 2.4          # silencio antes de hablar y reposo al final de cada escena
LENGTH_SCALE = 1.28            # >1 = más pausada
BLUE, INK, GREY = (23, 91, 169), (27, 31, 42), (88, 96, 112)
GREEN_B, SOFT, SOFTB = (200, 247, 213), (238, 249, 240), (233, 241, 252)
X0 = 150

# ---------------------------------------------------------------- fuentes
WORK.mkdir(parents=True, exist_ok=True)
FONTS = {}
for w_ in (400, 500, 700):
    p = WORK / f"roboto-{w_}.woff"
    if not p.exists():
        subprocess.run(["curl", "-sL", "-o", str(p),
                        f"https://cdn.jsdelivr.net/fontsource/fonts/roboto@latest/latin-{w_}-normal.woff"], check=True)
    FONTS[w_] = p


def font(size, weight=400):
    return ImageFont.truetype(str(FONTS[weight]), size)


# ---------------------------------------------------------------- guion
# Cada escena: sentences (texto en pantalla/subtítulo) y tts (lo que se pronuncia, si difiere).
SCENES = [
    dict(name="portada", s=[
        "Hola. Si alguna vez has pedido una actividad y te han devuelto algo que no encaja con tu clase, "
        "el problema casi nunca es la IA: es lo que no le has contado."]),
    dict(name="problema", s=[
        "Cuando pides una actividad en una sola línea, la IA tiene que decidir por ti el curso, el nivel, "
        "el tiempo, los agrupamientos y hasta la evidencia.",
        "Y lo decide sin conocer a tu grupo."]),
    dict(name="solucion", s=[
        "La solución es escribir un brief antes de pedir.",
        "No es un formulario: son seis datos que tú ya tienes en la cabeza y que la IA necesita para no inventar."]),
    dict(name="datos", s=[
        "Materia y curso.", "Objetivo de aprendizaje.", "Qué saben ya y qué errores son habituales.",
        "Cómo es el grupo, sin datos personales.", "Tiempo y recursos reales.", "Y qué formato quieres recibir."]),
    dict(name="ejemplo", s=[
        "Mira la diferencia.",
        "A la izquierda, una petición que deja todo abierto.",
        "A la derecha, el mismo tema con curso, objetivo, errores frecuentes, grupo, tiempo, recursos y una evidencia."]),
    dict(name="respuesta", s=[
        "Con el brief, la respuesta ya no es una idea suelta.",
        "Es una secuencia que cabe en una sesión y que puedes llevar al aula."]),
    dict(name="proyecto", s=[
        "El brief se guarda en tu proyecto «IA para docentes».",
        "Lo escribes una vez y solo cambias lo que cambia: el tema, el grupo o el objetivo."]),
    dict(name="errores", s=[
        "No pongas datos reales de tu alumnado.",
        "No dejes el objetivo en «repasar el tema»: di qué tienen que saber hacer.",
        "Y revisa el tiempo: la IA suele proponer más de lo que cabe en 55 minutos."],
         tts=[None, None, "Y revisa el tiempo: la IA suele proponer más de lo que cabe en cincuenta y cinco minutos."]),
    dict(name="revision", s=[
        "Antes de usarla, comprueba seis cosas:", "que encaja en tu currículo,", "que cabe en el tiempo,",
        "que tienes los recursos,", "que contempla la diversidad,", "que puedes recoger una evidencia",
        "y que no has pegado datos personales."]),
    dict(name="cierre", s=[
        "Ahora te toca a ti.",
        "Escribe tu brief, pide la actividad y guarda la que te quedes.",
        "La usarás en las próximas semanas."]),
]


# ---------------------------------------------------------------- voz
def synth(text, out_wav):
    key = hashlib.md5(f"{text}|{LENGTH_SCALE}|{VOICE.name}".encode()).hexdigest()[:12]
    cache = WORK / f"tts_{key}.wav"
    if not cache.exists():
        text = text.replace("«", "").replace("»", "")
        subprocess.run([str(PIPER), "-m", "piper", "-m", str(VOICE), "--speaker", "1",
                        "--length-scale", str(LENGTH_SCALE), "--noise-scale", "0.55", "--noise-w", "0.7",
                        "-f", str(cache)], input=text.encode(), check=True, capture_output=True)
    return cache


def read_wav(p):
    with wave.open(str(p)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a, sr


def build_audio():
    """Devuelve, por escena, la lista de inicios de frase y la duración total, y escribe scene_N.wav."""
    info = []
    for i, sc in enumerate(SCENES):
        parts, starts, t = [], [], LEAD
        sr = 22050
        chunks = [np.zeros(int(LEAD * sr), np.float32)]
        for k, text in enumerate(sc["s"]):
            tts = (sc.get("tts") or [None] * len(sc["s"]))[k] or text
            a, sr = read_wav(synth(tts, None))
            starts.append(t)
            chunks.append(a)
            t += len(a) / sr
            gap = 0.55 if text.rstrip()[-1] in ".?!:" else 0.3
            chunks.append(np.zeros(int(gap * sr), np.float32))
            t += gap
        speech_end = starts[-1] + len(a) / sr
        dur = speech_end + TAIL
        y = np.concatenate(chunks)
        n = int(dur * sr)
        y = np.pad(y, (0, max(0, n - len(y))))[:n]
        wavp = WORK / f"scene_{i}.wav"
        with wave.open(str(wavp), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
            w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        ends = [starts[k + 1] - (0.55 if sc["s"][k].rstrip()[-1] in ".?!:" else 0.3) if k + 1 < len(starts) else speech_end
                for k in range(len(starts))]
        info.append(dict(starts=starts, ends=ends, dur=dur, wav=wavp))
    return info


# ---------------------------------------------------------------- dibujo
def ease(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def tracked(draw, xy, txt, f, fill, track=2.5):
    x, y = xy
    for ch in txt:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + track
    return x


def wrap(txt, f, maxw):
    d = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    lines = []
    for para in txt.split("\n"):
        cur = ""
        for word in para.split(" "):
            t = (cur + " " + word).strip()
            if d.textlength(t, font=f) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur); cur = word
        lines.append(cur)
    return lines


def text_layer(txt, f, color, maxw=None, lh=1.32, track=0):
    lines = wrap(txt, f, maxw) if maxw else txt.split("\n")
    asc = f.size
    h = int(asc * lh * len(lines) + 8)
    w = (maxw or 1600) + 8
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for n, ln in enumerate(lines):
        if track:
            tracked(d, (2, n * asc * lh), ln, f, color, track)
        else:
            d.text((2, n * asc * lh), ln, font=f, fill=color)
    return im.crop(im.getbbox() and (0, 0, w, h))


def rrect(w, h, r, fill, outline=None, width=2):
    s = 3
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), r * s, fill=fill, outline=outline, width=width * s)
    return im.resize((w, h), Image.LANCZOS)


def card(w, h, title, body=None, fill=SOFT, outline=GREEN_B, tcol=INK, bcol=GREY, tsize=34, bsize=26, r=18, pad=30, kicker=None):
    im = rrect(w, h, r, fill, outline, 2)
    y = pad
    if kicker:
        d = ImageDraw.Draw(im)
        tracked(d, (pad, y), kicker, font(18, 700), BLUE, 2.2); y += 36
    t = text_layer(title, font(tsize, 500), tcol, w - 2 * pad)
    im.alpha_composite(t, (pad, y)); y += t.height + 6
    if body:
        b = text_layer(body, font(bsize, 400), bcol, w - 2 * pad)
        im.alpha_composite(b, (pad, y))
    return im


def check_layer(size=44):
    s = 4
    im = Image.new("RGBA", (size * s, size * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, size * s - 1, size * s - 1), fill=BLUE)
    pts = [(0.27, 0.52), (0.43, 0.67), (0.74, 0.35)]
    d.line([(x * size * s, y * size * s) for x, y in pts], fill="white", width=int(size * s * 0.09), joint="curve")
    return im.resize((size, size), Image.LANCZOS)


class El:
    def __init__(s, layer, x, y, t0, dur=0.7, mode="up", rise=34):
        s.layer, s.x, s.y, s.t0, s.dur, s.mode, s.rise = layer, x, y, t0, dur, mode, rise

    def paint(s, base, t):
        p = ease((t - s.t0) / s.dur)
        if p <= 0:
            return
        L = s.layer
        if s.mode == "wipe":
            w = max(1, int(L.width * p))
            L = L.crop((0, 0, w, L.height))
            a = L.getchannel("A")
            base.paste(L.convert("RGB"), (s.x, s.y), a)
            return
        if s.mode == "type":
            n = max(1, int(L.width * p))
            L = L.crop((0, 0, n, L.height))
            base.paste(L.convert("RGB"), (s.x, s.y), L.getchannel("A"))
            return
        y = s.y + int((1 - p) * s.rise) if s.mode == "up" else s.y
        a = L.getchannel("A")
        if p < 0.999:
            lut = [int(v * p) for v in range(256)]
            a = a.point(lut)
        base.paste(L.convert("RGB"), (s.x, y), a)


def bg_plain():
    im = Image.new("RGB", (W, H), (255, 255, 255))
    ImageDraw.Draw(im).rectangle((0, 0, W - 1, H - 1), outline=GREEN_B, width=12)
    return im


def bg_cover():
    ref = Image.open(WORK / "ref12.png").convert("RGB")
    im = Image.new("RGB", (W, H), (246, 249, 254))
    im.paste(ref.crop((1640, 0, W, H)), (1640, 0))
    return im


def bg_gradient():
    a = np.array([200, 247, 213], np.float32)
    b = np.array([147, 188, 255], np.float32)
    x = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    arr = (a * (1 - x) + b * x) * np.ones((H, 1, 1), np.float32)
    return Image.fromarray(arr.astype(np.uint8))


def head(kicker, title, t0=0.15, maxw=1400, size=68, tcol=INK):
    k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
    tracked(ImageDraw.Draw(k), (2, 2), kicker.upper(), font(21, 700), BLUE, 2.6)
    t = text_layer(title, font(size, 400), tcol, maxw, lh=1.18)
    return [El(k, X0, 118, t0, 0.5, rise=14), El(t, X0, 172, t0 + 0.2, 0.7)], 172 + t.height


# ---------------------------------------------------------------- escenas
def build_scene(i, st):
    """Devuelve (fondo, [El]) con los tiempos ligados a las frases de la locución."""
    S = st["starts"]; E = st["ends"]
    at = lambda k, f=0.0: S[k] + f * (E[k] - S[k]) - 0.05
    els = []
    sc = SCENES[i]["name"]

    if sc == "portada":
        k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
        tracked(ImageDraw.Draw(k), (2, 2), "SEMANA 2 · VÍDEO 1 · TRUCO PRÁCTICO", font(21, 700), BLUE, 2.6)
        t = text_layer("Seis datos que cambian la actividad", font(84, 400), INK, 1150, lh=1.15)
        ln = Image.new("RGBA", (84, 5), BLUE)
        sub = text_layer("El brief que convierte una petición genérica en una actividad usable", font(31, 400), GREY, 1100)
        els = [El(k, X0, 330, 0.2, 0.5, rise=14), El(t, X0, 390, 0.45, 0.9),
               El(ln, X0, 390 + t.height + 26, 1.2, 0.6, "wipe"), El(sub, X0, 390 + t.height + 62, 1.7, 0.8)]
        return bg_cover(), els

    if sc == "cierre":
        k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
        tracked(ImageDraw.Draw(k), (2, 2), "AHORA TE TOCA", font(21, 700), BLUE, 2.6)
        t = text_layer("T2.2 · Tu brief y tu actividad", font(84, 400), INK, 1150, lh=1.15)
        ln = Image.new("RGBA", (84, 5), BLUE)
        sub = text_layer("Diseña una actividad y guárdala para las semanas 3 y 4", font(31, 400), GREY, 1100)
        els = [El(k, X0, 330, at(0), 0.5, rise=14), El(t, X0, 390, at(0, 0.3), 0.9),
               El(ln, X0, 390 + t.height + 26, at(1), 0.6, "wipe"), El(sub, X0, 390 + t.height + 62, at(1, 0.3), 0.8)]
        return bg_cover(), els

    if sc == "problema":
        h, y = head("El problema", "Una línea, muchas decisiones")
        els += h
        bar = card(1500, 92, "", None, SOFTB, (200, 220, 245))
        d = ImageDraw.Draw(bar)
        tracked(d, (32, 36), "PETICIÓN", font(18, 700), BLUE, 2)
        d.text((190, 26), "«Hazme una actividad sobre el tema 3»", font=font(38, 400), fill=INK)
        els.append(El(bar, X0, 330, at(0, 0.0), 0.7))
        chips = ["Curso", "Nivel", "Tiempo", "Agrupamientos", "Recursos", "Evidencia"]
        x = X0
        for n, c in enumerate(chips):
            w = 40 + int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(c, font=font(34, 500))) + 40
            lay = card(w, 84, c, None, SOFT, GREEN_B, tsize=34, pad=40)
            lay = Image.new("RGBA", (w, 84), (0, 0, 0, 0)); lay.alpha_composite(rrect(w, 84, 42, SOFT, GREEN_B, 2))
            tx = text_layer(c, font(34, 500), INK); lay.alpha_composite(tx, (40, 18))
            els.append(El(lay, x, 520, at(0, 0.28 + n * 0.11), 0.55))
            x += w + 24
        q = text_layer("¿Quién decide todo esto?", font(34, 500), GREY)
        fin = text_layer("Como no se lo dices, lo decide por ti", font(54, 500), BLUE, 1500)
        els += [El(q, X0, 660, at(0, 0.88), 0.6), El(fin, X0, 750, at(1, 0.0), 0.8)]
        return bg_plain(), els

    if sc == "solucion":
        k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
        tracked(ImageDraw.Draw(k), (2, 2), "LA SOLUCIÓN", font(21, 700), BLUE, 2.6)
        t = text_layer("El brief de la actividad", font(72, 400), INK, 1400, lh=1.18)
        els += [El(k, X0, 118, 0.15, 0.5, rise=14), El(t, X0, 172, 0.35, 0.8)]
        items = [("1", "Se escribe una vez"), ("2", "Se guarda en el proyecto"), ("3", "Se cambia solo lo que cambia")]
        for n, (num, txt) in enumerate(items):
            lay = Image.new("RGBA", (1100, 120), (0, 0, 0, 0))
            lay.alpha_composite(rrect(1100, 120, 24, (255, 255, 255, 215), (255, 255, 255, 255), 2))
            dd = ImageDraw.Draw(lay)
            dd.ellipse((30, 30, 90, 90), fill=BLUE)
            nf = font(36, 700); dd.text((60, 60), num, font=nf, fill="white", anchor="mm")
            dd.text((125, 60), txt, font=font(46, 500), fill=INK, anchor="lm")
            els.append(El(lay, X0, 420 + n * 160, at(1, 0.15 + n * 0.3), 0.7))
        return bg_gradient(), els

    if sc == "datos":
        h, y = head("El brief", "Los seis datos")
        els += h
        data = [("1", "Materia y curso", "Con la etapa y el nivel."), ("2", "Objetivo", "Qué sabrán hacer al final."),
                ("3", "Qué saben ya", "Y qué errores son habituales."), ("4", "Grupo", "Sin datos personales."),
                ("5", "Tiempo y recursos", "Los reales, no los ideales."), ("6", "Formato y límites", "Qué quieres recibir y qué no.")]
        cw, ch, gx, gy = 540, 240, 40, 40
        for n, (num, tt, bd) in enumerate(data):
            lay = card(cw, ch, tt, bd, SOFT, GREEN_B, tsize=40, bsize=28, pad=36, kicker=f"DATO {num}")
            col, row = n % 3, n // 3
            els.append(El(lay, X0 + col * (cw + gx), 340 + row * (ch + gy), at(n, 0.0), 0.7))
        return bg_plain(), els

    if sc == "ejemplo":
        h, y = head("Un ejemplo", "La misma actividad, dos peticiones")
        els += h
        left = card(560, 440, "«Hazme una actividad sobre el ciclo del agua»", "Todo abierto: curso, nivel, tiempo, grupo, recursos y evidencia.",
                    (244, 245, 247), (214, 218, 226), tsize=38, bsize=28, pad=34, kicker="PETICIÓN CORTA")
        els.append(El(left, X0, 330, at(1, 0.0), 0.8))
        right = rrect(1100, 520, 22, BLUE)
        d = ImageDraw.Draw(right)
        tracked(d, (36, 30), "BRIEF DE LA ACTIVIDAD", font(18, 700), (190, 215, 250), 2.2)
        els.append(El(right, 740, 330, at(2, 0.0), 0.8))
        lines = ["Materia y curso: Ciencias, 1.º de ESO · cambios de estado del agua.",
                 "Objetivo: distinguir evaporación y ebullición.",
                 "Ya saben los tres estados, pero confunden ambos procesos.",
                 "Grupo heterogéneo que trabaja bien por parejas.",
                 "30 minutos dentro de una sesión de 55. Sin ordenadores.",
                 "Quiero inicio, desarrollo, cierre y una evidencia final."]
        for n, ln in enumerate(lines):
            lay = text_layer(ln, font(29, 400), (255, 255, 255), 1030)
            els.append(El(lay, 776, 392 + n * 66, at(2, 0.05 + n * 0.14), 0.9, "type"))
        return bg_plain(), els

    if sc == "respuesta":
        k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
        h, y = head("La misma IA", "Otra respuesta")
        els += h
        steps = [("INICIO · 5 MIN", "Predicción por parejas", "¿Qué le pasa al agua cuando la calentamos?"),
                 ("DESARROLLO · 20 MIN", "Estaciones por parejas", "Observar, medir y clasificar evaporación y ebullición."),
                 ("CIERRE · 5 MIN", "Evidencia de cinco minutos", "Tarjeta de salida con una frase propia de cada pareja.")]
        cw = 500
        for n, (kk, tt, bd) in enumerate(steps):
            lay = card(cw, 330, tt, bd, SOFT if n < 2 else (222, 236, 255), GREEN_B if n < 2 else (160, 195, 240),
                       tsize=38, bsize=28, pad=34, kicker=kk)
            els.append(El(lay, X0 + n * (cw + 50), 360, at(0, 0.45) if n == 0 else at(1, 0.0 + (n - 1) * 0.5), 0.8))
        note = text_layer("Cabe en una sesión de 55 minutos", font(36, 500), BLUE)
        els.append(El(note, X0, 770, at(1, 0.6), 0.7))
        return bg_plain(), els

    if sc == "proyecto":
        h, y = head("Dónde se guarda", "Guárdalo en tu proyecto")
        els += h
        box = rrect(1300, 470, 22, BLUE)
        ImageDraw.Draw(box)
        tracked(ImageDraw.Draw(box), (40, 30), "INSTRUCCIONES DEL PROYECTO «IA PARA DOCENTES»", font(18, 700), (190, 215, 250), 2.2)
        els.append(El(box, X0, 330, at(0, 0.3), 0.8))
        lines = ["MI BRIEF DE ACTIVIDADES", "Materia y curso:  [tu materia y curso]", "Objetivo habitual:  [lo que quieres que sepan hacer]",
                 "Cómo es mi grupo (sin datos personales):  […]", "Duración de las sesiones: 55 minutos.",
                 "Formato que quiero: inicio, desarrollo, cierre y evidencia."]
        for n, ln in enumerate(lines):
            lay = text_layer(ln, font(30, 700 if n == 0 else 400), (255, 255, 255), 1220)
            els.append(El(lay, X0 + 40, 410 + n * 60, at(1, 0.0 + n * 0.1), 0.8, "type"))
        note = text_layer("Cámbialo solo cuando cambie el tema, el grupo o el objetivo", font(36, 500), BLUE, 1500)
        els.append(El(note, X0, 850, at(1, 0.8), 0.7))
        return bg_plain(), els

    if sc == "errores":
        h, y = head("Cuidado", "Tres errores típicos")
        els += h
        data = [("Datos reales", "Ni nombres ni datos personales de tu alumnado."),
                ("Objetivo vago", "No «repasar el tema»: di qué tienen que saber hacer."),
                ("Tiempo sin revisar", "La IA suele proponer más de lo que cabe en 55 minutos.")]
        cw = 500
        for n, (tt, bd) in enumerate(data):
            lay = card(cw, 330, tt, bd, SOFT, GREEN_B, tsize=42, bsize=30, pad=36, kicker=f"ERROR {n + 1}")
            els.append(El(lay, X0 + n * (cw + 50), 360, at(n, 0.0), 0.8))
        return bg_plain(), els

    if sc == "revision":
        h, y = head("Antes de llevarla al aula", "Seis comprobaciones")
        els += h
        data = ["Currículo", "Tiempo", "Recursos", "Diversidad", "Evidencia", "Datos personales"]
        sub = ["Encaja con tu programación", "Cabe en la sesión", "Existen en tu centro", "Hay apoyo y reto", "Puedes recogerla",
               "No has pegado ninguno"]
        chk = check_layer(54)
        for n, (tt, ss) in enumerate(zip(data, sub)):
            col, row = n % 2, n // 2
            lay = Image.new("RGBA", (820, 120), (0, 0, 0, 0))
            lay.alpha_composite(rrect(820, 120, 20, SOFT, GREEN_B, 2))
            lay.alpha_composite(chk, (28, 33))
            d = ImageDraw.Draw(lay)
            d.text((110, 38), tt, font=font(38, 500), fill=INK, anchor="lm")
            d.text((110, 82), ss, font=font(26, 400), fill=GREY, anchor="lm")
            els.append(El(lay, X0 + col * 860, 340 + row * 150, at(n + 1, 0.0), 0.65))
        return bg_plain(), els

    raise ValueError(sc)


# ---------------------------------------------------------------- render
def render_scene(args):
    i, st = args
    bg, els = build_scene(i, st)
    dur = st["dur"]
    n = int(round(dur * FPS))
    out = WORK / f"scene_{i}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(st["wav"]), "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    fade = 0.35
    for f in range(n):
        t = f / FPS
        fr = bg.copy()
        for e in els:
            e.paint(fr, t)
        if t > dur - fade:
            a = (t - (dur - fade)) / fade
            fr = Image.blend(fr, bg, min(1, a * 1.0))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    return out


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def split_cue(text, maxc=42):
    """Reparte el texto en subtítulos de hasta dos líneas, cortando en signos de puntuación."""
    parts = re.split(r"(?<=[,:.;?!]) ", text)
    groups, cur = [], ""
    for p_ in parts:
        if len((cur + " " + p_).strip()) <= 2 * maxc or len(cur) < 14:
            cur = (cur + " " + p_).strip()
        else:
            groups.append(cur); cur = p_
    groups.append(cur)
    out = []
    for g in groups:
        if len(g) <= maxc:
            out.append([g]); continue
        words = g.split()
        best = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:]))))
        out.append([" ".join(words[:best]), " ".join(words[best:])])
    return out


def write_srt(info, header=10.0):
    cues, t0 = [], header
    for sc, st in zip(SCENES, info):
        for text, a, b in zip(sc["s"], st["starts"], st["ends"]):
            # frases largas: dos subtítulos de ≤ 2 líneas, repartidos por caracteres
            groups = split_cue(text)
            tot = sum(len(" ".join(g)) for g in groups)
            cur = a
            for g in groups:
                share = len(" ".join(g)) / tot
                end = cur + (b - a) * share
                cues.append((t0 + cur, t0 + end - 0.05, "\n".join(g)))
                cur = end
        t0 += st["dur"]
    with open(f"{OUT}.srt", "w", encoding="utf8") as fh:
        for n, (a, b, tx) in enumerate(cues, 1):
            fh.write(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{tx}\n\n")


def main():
    solo = "--solo-audio" in sys.argv
    only = None
    if "--escena" in sys.argv:
        only = int(sys.argv[sys.argv.index("--escena") + 1])
    if not (WORK / "ref12.png").exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "12", "-i", str(REF), "-frames:v", "1", str(WORK / "ref12.png")], check=True)
    info = build_audio()
    total = sum(s["dur"] for s in info)
    print("duración locución+escenas: %.1f s" % total, [round(s["dur"], 1) for s in info])
    write_srt(info)
    if solo:
        return
    jobs = [(i, info[i]) for i in range(len(SCENES)) if only is None or i == only]
    with Pool(min(len(jobs), 10)) as p:
        p.map(render_scene, jobs)
    if only is not None:
        return
    inputs = [str(PLANT / "CABECERA_CEFIRE_IAYPC.mp4")] + [str(WORK / f"scene_{i}.mp4") for i in range(len(SCENES))] + \
             [str(PLANT / "CRÉDITOS_OPCIÓN_BY-SA.mp4")]
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for x in inputs:
        cmd += ["-i", x]
    fl = ""
    for n in range(len(inputs)):
        fl += f"[{n}:v]scale={W}:{H},fps={FPS},format=yuv420p,setsar=1[v{n}];[{n}:a]aresample=48000,aformat=channel_layouts=stereo[a{n}];"
    fl += "".join(f"[v{n}][a{n}]" for n in range(len(inputs))) + f"concat=n={len(inputs)}:v=1:a=1[v][a0];"
    fl += "[a0]loudnorm=I=-16:TP=-1.5:LRA=11[a]"
    cmd += ["-filter_complex", fl, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", f"{OUT}.mp4"]
    subprocess.run(cmd, check=True)
    print("OK", OUT)


if __name__ == "__main__":
    main()
