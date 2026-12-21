#!/usr/bin/env python3
"""Genera el vídeo 2 de la Semana 2 («De la actividad a una aplicación con Canva IA»)
y el vídeo completo de la semana (vídeo 1 + vídeo 2 con una sola cabecera y unos créditos).

Reutiliza las funciones de generar_video1.py (voz Piper femenina, animación de texto,
cabecera y créditos de ../../plantillas/) y las capturas de ../img/.
Uso: python3 generar_video2.py [--solo-audio] [--escena N] [--sin-completo]
"""
import subprocess, sys
from pathlib import Path

from PIL import Image, ImageDraw

import generar_video1 as g
from generar_video1 import (El, ImageDraw, W, H, X0, FPS, BLUE, INK, GREY, GREEN_B, SOFT, SOFTB, card, rrect, text_layer,
                            tracked, font, head, bg_plain, bg_cover, bg_gradient, check_layer)

HERE = Path(__file__).resolve().parent
IMG = HERE.parent / "img"
g.WORK = Path("/tmp/opencode/video2b")
g.WORK.mkdir(parents=True, exist_ok=True)
g.OUT = HERE / "video-2-de-la-actividad-a-una-aplicacion-con-canva-ia"
WORK1 = Path("/tmp/opencode/video2")

SCENES2 = [
    dict(name="portada", s=["Hola.", "Hoy vas a convertir tu actividad en una aplicación que el alumnado puede usar, sin escribir una línea de código."]),
    dict(name="vibecoding", s=["Se llama vibecoding: tú describes lo que quieres con tus palabras, la IA programa la aplicación y tú la pruebas.",
                              "En Canva IA está en el botón Programar."]),
    dict(name="donde", s=["Entras en Canva, abres la pestaña Canva IA y pulsas Programar.",
                         "A la izquierda tendrás el chat y a la derecha, la vista previa de lo que genera."]),
    dict(name="prompt1", s=["Empezamos con un prompt corto, como este.",
                           "La aplicación funciona, pero pide el email y un tema de interés que nadie ha pedido.",
                           "Como no le has dicho nada, la IA lo decide por ti."]),
    dict(name="versiones", s=["Después, vas pidiendo cambios de uno en uno.", "Así sabes qué ha provocado cada uno.",
                             "Cada petición genera una versión nueva, y siempre puedes volver atrás."]),
    dict(name="falla", s=["Cuando algo no funciona, díselo tal cual.", "En el ejemplo, el vídeo incrustado no se veía.",
                         "Bastó con decir que no funcionaba y pedir un botón que lo abriera en YouTube."]),
    dict(name="prueba", s=["Pruébala como si fueras alumno, con datos inventados.",
                          "Responde bien, responde mal, y mira en la pestaña Datos que las respuestas llegan a la hoja de cálculo."]),
    dict(name="datos", s=["Cuidado con los datos.", "Una aplicación publicada es una página web pública.",
                         "No uses nombres reales, pide solo lo imprescindible y mira qué ve cualquier persona que abra el enlace."]),
    dict(name="publicar", s=["Cuando la hayas revisado, pulsa Publicar y elige un nombre.",
                            "Tendrás una dirección propia que puedes compartir con tus compañeros en el foro."]),
    dict(name="cierre", s=["Ahora te toca.", "Prueba un prompt corto, luego uno con tu brief, pide dos cambios, pruébala y publícala.",
                          "Guarda los prompts de cada versión."]),
]


def shot(name, maxw, maxh):
    """Captura con esquinas redondeadas y borde, ajustada a una caja."""
    im = Image.open(IMG / f"{name}.png").convert("RGB")
    r = min(maxw / im.width, maxh / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    s = 3
    mask = Image.new("L", (im.width * s, im.height * s), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width * s - 1, im.height * s - 1), 18 * s, fill=255)
    mask = mask.resize(im.size, Image.LANCZOS)
    out = Image.new("RGBA", (im.width + 6, im.height + 6), (0, 0, 0, 0))
    border = rrect(im.width + 6, im.height + 6, 20, (200, 220, 245, 255))
    out.alpha_composite(border)
    inner = im.convert("RGBA"); inner.putalpha(mask)
    out.alpha_composite(inner, (3, 3))
    return out


def kicker(txt):
    k = Image.new("RGBA", (900, 36), (0, 0, 0, 0))
    tracked(ImageDraw.Draw(k), (2, 2), txt.upper(), font(21, 700), BLUE, 2.6)
    return k


def build_scene(i, st):
    S = st["starts"]; E = st["ends"]
    at = lambda k, f=0.0: S[k] + f * (E[k] - S[k]) - 0.05
    els = []
    sc = SCENES2[i]["name"]

    if sc == "portada":
        t = text_layer("De la actividad a una aplicación con Canva IA", font(80, 400), INK, 1250, lh=1.15)
        ln = Image.new("RGBA", (84, 5), BLUE)
        sub = text_layer("Describe, prueba y cambia una cosa cada vez", font(31, 400), GREY, 1100)
        y = 330
        els = [El(kicker("SEMANA 2 · VÍDEO 2 · TRUCO PRÁCTICO"), X0, y, 0.2, 0.5, rise=14), El(t, X0, y + 60, 0.45, 0.9),
               El(ln, X0, y + 60 + t.height + 26, 1.2, 0.6, "wipe"), El(sub, X0, y + 60 + t.height + 62, at(1, 0.3), 0.8)]
        return bg_cover(), els

    if sc == "cierre":
        t = text_layer("T2.3 · Vibecoding con Canva IA", font(84, 400), INK, 1250, lh=1.15)
        ln = Image.new("RGBA", (84, 5), BLUE)
        sub = text_layer("Prompt corto, prompt con brief, dos cambios, prueba y publicación", font(31, 400), GREY, 1200)
        els = [El(kicker("AHORA TE TOCA"), X0, 330, at(0), 0.5, rise=14), El(t, X0, 390, at(0, 0.3), 0.9),
               El(ln, X0, 390 + t.height + 26, at(1), 0.6, "wipe"), El(sub, X0, 390 + t.height + 62, at(1, 0.3), 0.8)]
        return bg_cover(), els

    if sc == "vibecoding":
        h, y = head("Qué es", "Vibecoding")
        els += h
        steps = [("1", "Describes", "Lo que quieres, con tus palabras."), ("2", "La IA programa", "Genera la aplicación y su vista previa."),
                 ("3", "Tú la pruebas", "Como si fueras alumno.")]
        for n, (num, tt, bd) in enumerate(steps):
            lay = card(500, 270, tt, bd, SOFT, GREEN_B, tsize=44, bsize=30, pad=36, kicker=f"PASO {num}")
            els.append(El(lay, X0 + n * 550, 340, at(0, 0.18 + n * 0.25), 0.8))
        btn = Image.new("RGBA", (520, 96), (0, 0, 0, 0))
        btn.alpha_composite(rrect(520, 96, 48, (30, 28, 56, 255)))
        ImageDraw.Draw(btn).text((260, 48), "</> Programar", font=font(42, 500), fill="white", anchor="mm")
        els.append(El(btn, X0, 700, at(1, 0.0), 0.8))
        note = text_layer("El botón de Canva IA", font(30, 400), GREY)
        els.append(El(note, X0 + 560, 730, at(1, 0.3), 0.6))
        return bg_plain(), els

    if sc == "donde":
        h, y = head("Dónde está", "Canva IA · Programar")
        els += h
        a = shot("canva-programar", 840, 560)
        b = shot("versiones-chat", 780, 560)
        els.append(El(a, X0, 330, at(0, 0.1), 0.9))
        els.append(El(b, X0 + 900, 330, at(1, 0.1), 0.9))
        c1 = text_layer("1 · Pestaña Canva IA y botón Programar", font(30, 500), BLUE, 840)
        c2 = text_layer("2 · Chat a la izquierda, vista previa a la derecha", font(30, 500), BLUE, 780)
        els += [El(c1, X0, 330 + a.height + 24, at(0, 0.5), 0.6), El(c2, X0 + 900, 330 + b.height + 24, at(1, 0.4), 0.6)]
        return bg_plain(), els

    if sc == "prompt1":
        h, y = head("Versión 1", "Un prompt pobre, a propósito")
        els += h
        pr = rrect(1620, 100, 18, (59, 47, 99, 255))
        d = ImageDraw.Draw(pr)
        d.text((36, 50), "Generar un formulario para mi clase flipped classroom. Título «LE DAMOS LA VUELTA A LA CLASE».",
               font=font(31, 400), fill="white", anchor="lm")
        els.append(El(pr, X0, 320, at(0, 0.0), 0.8))
        im = shot("v1-prompt-resultado", 1620, 480)
        els.append(El(im, X0 + (1620 - im.width) // 2, 450, at(1, 0.0), 0.9))
        fin = text_layer("La IA rellena los huecos por ti", font(46, 500), BLUE, 1600)
        els.append(El(fin, X0, 450 + im.height + 18, at(2, 0.0), 0.8))
        return bg_plain(), els

    if sc == "versiones":
        h, y = head("Una petición cada vez", "Cuatro versiones")
        els += h
        rows = [("VERSIÓN 1", "Un formulario con título", "Pide email y tema de interés: lo inventa la IA"),
                ("VERSIÓN 2", "«Solo necesito el nombre y el título del vídeo»", "Se simplifica, pero el vídeo no se ve"),
                ("VERSIÓN 3", "La dirección del vídeo y dos preguntas", "Aparecen los campos, el vídeo sigue sin verse"),
                ("VERSIÓN 4", "«El vídeo no funciona: cambia el campo por un botón»", "Versión final: botón rojo «Ver vídeo en YouTube»")]
        for n, (kk, a_, b_) in enumerate(rows):
            lay = Image.new("RGBA", (1620, 130), (0, 0, 0, 0))
            lay.alpha_composite(rrect(1620, 130, 22, (222, 236, 255) if n == 3 else SOFT, (160, 195, 240) if n == 3 else GREEN_B, 2))
            d = ImageDraw.Draw(lay)
            tracked(d, (36, 24), kk, font(18, 700), BLUE, 2.2)
            d.text((36, 50), a_, font=font(36, 500), fill=INK)
            d.text((36, 94), b_, font=font(26, 400), fill=GREY)
            t = at(0, 0.1 + n * 0.22) if n < 3 else at(1, 0.0)
            els.append(El(lay, X0, 330 + n * 150, t, 0.7))
        back = text_layer("Cada petición crea una versión nueva y puedes volver atrás", font(34, 500), BLUE, 1600)
        els.append(El(back, X0, 330 + 4 * 150 + 10, at(2, 0.1), 0.7))
        return bg_plain(), els

    if sc == "falla":
        h, y = head("Cuando algo falla", "Díselo tal cual")
        els += h
        q = Image.new("RGBA", (1620, 84), (0, 0, 0, 0))
        q.alpha_composite(rrect(1620, 84, 18, (59, 47, 99, 255)))
        ImageDraw.Draw(q).text((36, 42), "«El enlace incrustado del vídeo no funciona. Cámbialo por un botón rojo…»", font=font(32, 400),
                               fill="white", anchor="lm")
        els.append(El(q, X0, 320, at(0, 0.0), 0.8))
        a = shot("v2-video-no-se-ve", 790, 480)
        b = shot("v4-cambios", 790, 480)
        els.append(El(a, X0, 440, at(1, 0.05), 0.9))
        els.append(El(b, X0 + 830, 440, at(2, 0.1), 0.9))
        l1 = text_layer("Versión 2 · el vídeo no se ve", font(28, 500), GREY, 790)
        l2 = text_layer("Versión 4 · botón que abre YouTube", font(28, 500), BLUE, 790)
        els += [El(l1, X0, 440 + max(a.height, b.height) + 18, at(1, 0.4), 0.6),
                El(l2, X0 + 830, 440 + max(a.height, b.height) + 18, at(2, 0.4), 0.6)]
        return bg_plain(), els

    if sc == "prueba":
        h, y = head("Antes de publicar", "Pruébala como alumno")
        els += h
        im = shot("v1-datos-hoja", 1180, 660)
        els.append(El(im, X0, 330, at(1, 0.2), 0.9))
        chips = [("Datos ficticios", at(0, 0.1)), ("Responde bien y mal", at(1, 0.0)), ("Mira la pestaña Datos", at(1, 0.5))]
        for n, (c, t) in enumerate(chips):
            lay = card(380, 120, c, None, SOFT, GREEN_B, tsize=32, pad=28)
            lay = Image.new("RGBA", (380, 120), (0, 0, 0, 0)); lay.alpha_composite(rrect(380, 120, 22, SOFT, GREEN_B, 2))
            lay.alpha_composite(text_layer(c, font(32, 500), INK, 330), (28, 36))
            els.append(El(lay, X0 + 1240, 340 + n * 150, t, 0.7))
        return bg_plain(), els

    if sc == "datos":
        h, y = head("Cuidado", "Una web pública")
        els += h
        data = [("Sin nombres reales", "Alias, número de lista o ningún dato."), ("Solo lo imprescindible", "Si no necesitas un campo, quítalo."),
                ("Mira qué ve cualquiera", "Ábrela en una ventana privada.")]
        for n, (tt, bd) in enumerate(data):
            lay = card(500, 300, tt, bd, SOFT, GREEN_B, tsize=42, bsize=30, pad=36, kicker=f"AVISO {n + 1}")
            els.append(El(lay, X0 + n * 550, 360, at(n, 0.0) if n else at(1, 0.4), 0.8))
        return bg_plain(), els

    if sc == "publicar":
        h, y = head("Último paso", "Publicar")
        els += h
        im = shot("publicar", 1100, 560)
        els.append(El(im, X0, 330, at(0, 0.2), 0.9))
        lay = Image.new("RGBA", (460, 150), (0, 0, 0, 0))
        lay.alpha_composite(rrect(460, 150, 22, (222, 236, 255), (160, 195, 240), 2))
        d = ImageDraw.Draw(lay)
        tracked(d, (30, 24), "TU DIRECCIÓN", font(18, 700), BLUE, 2.2)
        d.text((30, 86), "tu-actividad.my.canva.site", font=font(27, 500), fill=INK, anchor="lm")
        els.append(El(lay, X0 + 1170, 380, at(1, 0.1), 0.8))
        foro = text_layer("Compártela en el foro", font(34, 500), BLUE, 460)
        els.append(El(foro, X0 + 1170, 560, at(1, 0.5), 0.7))
        return bg_plain(), els
    raise ValueError(sc)


def concat(files, out):
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for x in files:
        cmd += ["-i", str(x)]
    n = len(files)
    fl = "".join(f"[{k}:v]scale={W}:{H},fps={FPS},format=yuv420p,setsar=1[v{k}];[{k}:a]aresample=48000,aformat=channel_layouts=stereo[a{k}];"
                 for k in range(n))
    fl += "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a0];[a0]loudnorm=I=-16:TP=-1.5:LRA=11[a]"
    cmd += ["-filter_complex", fl, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)


def main():
    completo = "--sin-completo" not in sys.argv and "--solo-audio" not in sys.argv and "--escena" not in sys.argv
    if "--sin-completo" in sys.argv:
        sys.argv.remove("--sin-completo")
    g.SCENES = SCENES2
    g.build_scene = build_scene
    g.main()
    if completo:
        plant = g.PLANT
        files = [plant / "CABECERA_CEFIRE_IAYPC.mp4"]
        files += [WORK1 / f"scene_{i}.mp4" for i in range(10)]
        files += [g.WORK / f"scene_{i}.mp4" for i in range(len(SCENES2))]
        files += [plant / "CRÉDITOS_OPCIÓN_BY-SA.mp4"]
        missing = [f for f in files if not Path(f).exists()]
        if missing:
            print("Faltan escenas del vídeo 1 (ejecuta generar_video1.py antes):", missing[:2]); return
        out = HERE / "video-semana-2-completo.mp4"
        concat(files, out)
        print("OK", out)


if __name__ == "__main__":
    main()
