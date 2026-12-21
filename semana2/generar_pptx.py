#!/usr/bin/env python3
"""Genera las presentaciones PowerPoint de la Semana 2 a partir de los .md de la semana.

Reutiliza como base las presentaciones de la Semana 1 (portada, índice, marco y banda
lateral) en sus dos formatos: 16:9 «AI Fluency» y A4 vertical «plantilla CEFIRE».

Uso: python3 generar_pptx.py            (escribe los 6 .pptx en esta carpeta)
Requisitos: python-pptx, Pillow y las fuentes Roboto (para medir el texto).
"""
import copy, math, re, sys
from pathlib import Path

from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "semana1"
FONTDIR = Path("/tmp/opencode/video2")
INK, BODY = RGBColor(0x16, 0x18, 0x1D), RGBColor(0x2E, 0x33, 0x3D)
BLUE = RGBColor(0x17, 0x5B, 0xA9)
IN = 914400

DECKS = [  # (md, base 16:9, base vertical, nombre 16:9, nombre vertical)
    ("apuntes", "Semana 1 · Apuntes · AI Fluency.pptx", "Semana 1 - Apuntes (plantilla CEFIRE vertical).pptx",
     "Semana 2 · Apuntes · Actividades.pptx", "Semana 2 - Apuntes (plantilla CEFIRE vertical).pptx"),
    ("tareas", "Semana 1 · Tareas · AI Fluency.pptx", "Semana 1 - Tareas (plantilla CEFIRE vertical).pptx",
     "Semana 2 · Tareas · Actividades.pptx", "Semana 2 - Tareas (plantilla CEFIRE vertical).pptx"),
    ("para-saber-mas", "Semana 1 · Para saber más · AI Fluency.pptx", "Semana 1 - Para saber mas (plantilla CEFIRE vertical).pptx",
     "Semana 2 · Para saber más · Actividades.pptx", "Semana 2 - Para saber mas (plantilla CEFIRE vertical).pptx"),
]

FORMATS = {
    "wide": dict(cols=[1.05, 7.05], colw=5.5, top=1.95, bottom=6.95, title_pt=40, body=14, table=10.5, code=10.5, h2=20,
                 title_xy=(1.05, 0.87), title_w=11.4, title_min=28, pack=False, gap=0.14),
    "tall": dict(cols=[1.44], colw=6.25, top=1.63, bottom=10.9, title_pt=28, body=11, table=9, code=9.5, h2=18,
                 title_xy=(1.44, 0.78), title_w=6.25, title_min=20, pack=True, gap=0.12),
}

# ---------------------------------------------------------------- medición
_F = {}


def _font(bold):
    k = 700 if bold else 400
    if k not in _F:
        _F[k] = ImageFont.truetype(str(FONTDIR / f"roboto-{k}.woff"), 100)
    return _F[k]


def tw(text, pt, bold=False, mono=False):
    if mono:
        return len(text) * 0.6 * pt / 72
    return _font(bold).getlength(text) / 100 * pt / 72


def lh(pt):
    return pt * 1.172 * 1.1 / 72


# ---------------------------------------------------------------- markdown
def inline(s):
    """Devuelve runs [(texto, negrita, cursiva, código)]."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("➕ ", "").replace("&nbsp;", " ")
    out = []
    for m in re.finditer(r"\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|([^*`]+|\*|`)", s):
        if m.group(1):
            out.append((m.group(1), True, False, False))
        elif m.group(2):
            out.append((m.group(2), False, True, False))
        elif m.group(3):
            out.append((m.group(3), False, False, True))
        else:
            out.append((m.group(4), False, False, False))
    return out


def plain(s):
    return "".join(r[0] for r in inline(s))


def parse(path):
    lines = Path(path).read_text(encoding="utf8").splitlines()
    sections, cur, intro, i = [], None, [], 0
    in_details = False

    def start(title, tag=None):
        nonlocal cur
        cur = dict(title=title, blocks=[], details=tag)
        sections.append(cur)

    def add(b):
        (cur["blocks"] if cur else intro).append(b)

    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith("> **Borrador") or st.startswith("# ") or st.startswith("<!--") or not st:
            i += 1; continue
        if st.startswith(">"):
            add(("p", inline(st.lstrip("> ").strip()))); i += 1; continue
        if st.startswith("### "):
            add(("p", [(plain(st[4:]), True, False, False)])); i += 1; continue
        if st.startswith("## "):
            start(st[3:].strip()); i += 1; continue
        if st == "<details>":
            in_details = True; i += 1; continue
        if st == "</details>":
            in_details = False; i += 1; continue
        if st.startswith("<summary>"):
            t = plain(re.sub(r"</?summary>", "", st)).strip()
            m = re.match(r"(.*?\))\s*:\s*(.*)", t)
            start(m.group(1) if m else t, True)
            if m:
                cur["blocks"].append(("p", [(m.group(2)[:1].upper() + m.group(2)[1:], True, False, False)]))
            i += 1; continue
        if st.startswith("```"):
            i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            ind = min((len(x) - len(x.lstrip()) for x in buf if x.strip()), default=0)
            add(("code", "\n".join(x[ind:] for x in buf).rstrip())); i += 1; continue
        if st.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append([plain(c) for c in cells])
                i += 1
            add(("table", rows)); continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", ln)
        if m:
            lvl = 1 if len(m.group(1)) >= 2 else 0
            ordered = m.group(2)[0].isdigit()
            txt = re.sub(r"^\[[ x]\]\s*", "", m.group(3))
            add(("li", inline(txt), ordered, int(m.group(2)[:-1]) if ordered else 0, lvl)); i += 1; continue
        buf = [st]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(\s*)([-*]|\d+\.)\s+|^\||^```|^#|^<|^>", lines[i]):
            buf.append(lines[i].strip()); i += 1
        add(("p", inline(" ".join(buf))))
    return intro, sections


# ---------------------------------------------------------------- alturas
def wrap_count(runs, width, pt, mono_all=False):
    toks = []
    for text, b, it, code in runs:
        for w in re.findall(r"\S+\s*", text):
            toks.append((w, b, code))
    lines, cur = 1, 0.0
    width *= 0.94
    for w, b, code in toks:
        wd = tw(w, pt, b, code)
        if cur + tw(w.rstrip(), pt, b, code) > width and cur > 0:
            lines += 1; cur = 0.0
        cur += wd
    return lines


def block_height(b, fmt, width):
    pt = fmt["body"]
    kind = b[0]
    if kind == "p":
        return wrap_count(b[1], width, pt) * lh(pt) + 0.1
    if kind == "li":
        ind = 0.28 + 0.28 * b[4]
        return wrap_count(b[1], width - ind, pt) * lh(pt) + 0.07
    if kind == "code":
        mx = max(1, int((width - 0.3) / (0.6 * fmt["code"] / 72)))
        n = sum(max(1, math.ceil(len(x) / mx)) for x in b[1].split("\n"))
        return n * fmt["code"] * 1.2 / 72 + 0.3
    raise ValueError(kind)


def table_layout(rows, fmt, width):
    pt = fmt["table"]
    n = len(rows[0])
    need = [max(tw(r[c], pt, r is rows[0]) + 0.2 for r in rows) for c in range(n)]
    mins = [min(need[c], 0.9) for c in range(n)]
    ws = [max(mins[c], need[c]) for c in range(n)]
    tot = sum(ws)
    if tot > width:
        # reparte: columnas cortas conservan su ancho, las largas se reducen
        fixed = [c for c in range(n) if ws[c] <= width / n]
        rest = [c for c in range(n) if c not in fixed]
        free = width - sum(ws[c] for c in fixed)
        sw = sum(ws[c] for c in rest)
        ws = [ws[c] if c in fixed else ws[c] / sw * free for c in range(n)]
    else:
        ws = [w / tot * width for w in ws]
    hs = []
    for r in rows:
        m = max(wrap_count([(r[c], r is rows[0], False, False)], ws[c] - 0.16, pt) for c in range(n))
        hs.append(m * lh(pt) + 0.15)
    return ws, hs


# ---------------------------------------------------------------- pptx helpers
def rpr(run, pt, bold=False, italic=False, code=False, color=BODY):
    f = run.font
    f.size = Pt(pt); f.bold = bold; f.italic = italic
    f.name = "Courier New" if code else "Roboto"
    f.color.rgb = color


def add_text(slide, x, y, w, h, runs_list, pt, color=BODY, bold_all=False, bullet=None, lvl=0, spc_after=0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(max(h, 0.2)))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    pPr = p._p.get_or_add_pPr()
    ln = etree.SubElement(pPr, qn("a:lnSpc")); etree.SubElement(ln, qn("a:spcPct")).set("val", "110000")
    if spc_after:
        sa = etree.SubElement(pPr, qn("a:spcAft")); etree.SubElement(sa, qn("a:spcPts")).set("val", str(int(spc_after * 100)))
    if bullet is not None:
        marl = int((0.28 + 0.28 * lvl) * IN)
        pPr.set("marL", str(marl)); pPr.set("indent", str(-int(0.26 * IN)))
        bc = etree.SubElement(pPr, qn("a:buClr")); etree.SubElement(bc, qn("a:srgbClr")).set("val", "175BA9")
        if bullet == "•":
            etree.SubElement(pPr, qn("a:buChar")).set("char", "•" if lvl == 0 else "–")
        else:
            bn = etree.SubElement(pPr, qn("a:buAutoNum")); bn.set("type", "arabicPeriod"); bn.set("startAt", str(bullet))
    for text, b, it, code in runs_list:
        r = p.add_run(); r.text = text
        rpr(r, pt, b or bold_all, it, code, color)
    return tb


def add_code(slide, x, y, w, h, text, pt):
    from pptx.enum.shapes import MSO_SHAPE
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(0xF3, 0xF8, 0xFF)
    sh.line.color.rgb = RGBColor(0x8F, 0xB5, 0xF0); sh.line.width = Pt(0.75)
    sh.shadow.inherit = False
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.14); tf.margin_top = tf.margin_bottom = Inches(0.1)
    tf.vertical_anchor = 1
    for n, ln in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
        p.alignment = 1
        r = p.add_run(); r.text = ln or " "
        rpr(r, pt, code=True, color=RGBColor(0x1F, 0x2A, 0x44))
    return sh


def _border(cell, color="D5DBE5"):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        ln = etree.SubElement(tcPr, qn(tag)); ln.set("w", "6350")
        sf = etree.SubElement(ln, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr")).set("val", color)
    return tcPr


def add_table(slide, x, y, rows, ws, hs, pt):
    gs = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(sum(ws)), Inches(sum(hs)))
    tbl = gs.table
    tblPr = tbl._tbl.tblPr
    for a in ("firstRow", "bandRow"):
        tblPr.set(a, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)
    for c, w in enumerate(ws):
        tbl.columns[c].width = Inches(w)
    for r, h in enumerate(hs):
        tbl.rows[r].height = Inches(h)
        for c, txt in enumerate(rows[r]):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.08); cell.margin_top = cell.margin_bottom = Inches(0.045)
            tf = cell.text_frame; tf.word_wrap = True
            run = tf.paragraphs[0].add_run(); run.text = txt or " "
            rpr(run, pt, bold=(r == 0), color=INK if r == 0 else BODY)
            tcPr = _border(cell)
            fill = etree.SubElement(tcPr, qn("a:solidFill"))
            etree.SubElement(fill, qn("a:srgbClr")).set("val", "CDFFD8" if r == 0 else "FFFFFF")
    return gs


# ---------------------------------------------------------------- manejo de diapositivas
def new_slide_like(prs, proto, title, fmt):
    new = prs.slides.add_slide(proto.slide_layout)
    tree = new.shapes._spTree
    for el in list(tree):
        if el.tag in (qn("p:sp"), qn("p:pic"), qn("p:grpSp"), qn("p:graphicFrame"), qn("p:cxnSp")):
            tree.remove(el)
    rid_map = {}
    for rid, rel in proto.part.rels.items():
        if "image" in rel.reltype:
            rid_map[rid] = new.part.relate_to(rel.target_part, rel.reltype)
    title_el = None
    for sh in proto.shapes:
        keep = sh.is_placeholder or sh.name == "Título" or sh.name.startswith(("Shape 0", "Group", "Image")) and not (
            sh.has_text_frame and sh.text_frame.text.strip())
        if not keep:
            continue
        el = copy.deepcopy(sh._element)
        for node in el.iter():
            for k, v in list(node.attrib.items()):
                if k == qn("r:embed") and v in rid_map:
                    node.set(k, rid_map[v])
        tree.append(el)
        if sh.is_placeholder or sh.name == "Título":
            title_el = el
    # título: primer run, resto fuera
    from pptx.shapes.autoshape import Shape
    ts = [s for s in new.shapes if s._element is title_el][0]
    tf = ts.text_frame
    p0 = tf.paragraphs[0]
    for p in tf.paragraphs[1:]:
        p._p.getparent().remove(p._p)
    for r in p0.runs[1:]:
        r._r.getparent().remove(r._r)
    run = p0.runs[0]
    run.text = title
    size = fmt["title_pt"]
    while tw(title, size) > fmt["title_w"] - 0.1 and size > fmt["title_min"]:
        size -= 1
    run.font.size = Pt(size)
    ts.left, ts.top = Inches(fmt["title_xy"][0]), Inches(fmt["title_xy"][1])
    ts.width, ts.height = Inches(fmt["title_w"]), Inches(0.68 if fmt["pack"] is False else 0.6)
    tf.word_wrap = True
    tf.vertical_anchor = 1
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return new


def renumber_ids(slide):
    ids = iter(range(2, 10000))
    for el in slide.shapes._spTree.iter():
        if el.tag == qn("p:cNvPr"):
            el.set("id", str(next(ids)))


def drop_slide(prs, slide):
    lst = prs.slides._sldIdLst
    for sid in list(lst):
        if prs.part.related_part(sid.rId) is slide.part:
            prs.part.drop_rel(sid.rId); lst.remove(sid)


def build_deck(md, base, out, fkey):
    fmt = FORMATS[fkey]
    intro, sections = parse(HERE / f"{md}.md")
    prs = Presentation(base)
    slides = list(prs.slides)
    cover, index, proto = slides[0], slides[1], slides[2]

    # portada: solo cambia el módulo (el subtítulo «Tareas»/«Para saber más» ya viene de la base)
    for sh in cover.shapes:
        if sh.has_text_frame and "MÓDULO" in sh.text_frame.text:
            r = sh.text_frame.paragraphs[0].runs
            r[0].text = "MÓDULO 2: ACTIVIDADES"
            for x in r[1:]:
                x.text = ""

    # índice
    entries, i = [], 0
    while i < len(sections):
        s = sections[i]
        if s["details"]:
            j = i
            while j + 1 < len(sections) and sections[j + 1]["details"]:
                j += 1
            if j == i:
                entries.append(re.sub(r"\s*\(opcional\)", "", s["title"]))
            else:
                a = re.match(r"(O\d+)", s["title"]).group(1); b = re.match(r"(O\d+)", sections[j]["title"]).group(1)
                entries.append(f"{a} a {b} · Opcionales")
            i = j + 1
        else:
            entries.append(re.sub(r"^\d+\.\s*", "", re.sub(r"\s*\((obligatoria)\)", "", s["title"])).split(":")[0])
            i += 1
    build_index(index, entries, plain_text(intro[0][1]) if intro else "", fkey)

    # contenido
    slides_made = []
    for sl in layout_sections(sections, fmt):
        slides_made.append(sl)
    for spec in slides_made:
        draw_slide(prs, proto, spec, fmt)
    for s in slides[2:]:
        drop_slide(prs, s)
    prs.save(out)
    return len(slides_made) + 2, entries


def plain_text(runs):
    return "".join(r[0] for r in runs)


def build_index(slide, entries, intro, fkey):
    shapes = list(slide.shapes)
    if fkey == "wide":
        nums = [s for s in shapes if s.has_text_frame and re.fullmatch(r"\d\d", s.text_frame.text.strip())]
        labs = [s for s in shapes if s.name.startswith("Text") and s.has_text_frame and s not in nums and
                s.top > Inches(3) and s.top < Inches(5.5)]
        num_t, lab_t = copy.deepcopy(nums[0]._element), copy.deepcopy(labs[0]._element)
        for s in nums + labs:
            s._element.getparent().remove(s._element)
        tree = slide.shapes._spTree
        per = math.ceil(len(entries) / 2)
        step = 0.505 if per <= 4 else 0.42
        for n, label in enumerate(entries):
            col, row = divmod(n, per)
            x = 3.41 + col * 4.03; y = 3.18 + row * step
            ne, le = copy.deepcopy(num_t), copy.deepcopy(lab_t)
            set_xfrm(ne, x, y); set_xfrm(le, x + 0.49, y + 0.06, w=3.35)
            set_text(ne, f"{n + 1:02d}"); set_text(le, label)
            tree.append(ne); tree.append(le)
        for s in shapes:
            if s.has_text_frame and s.top > Inches(5.4) and s.name.startswith("Text"):
                set_shape_text(s, intro)
    else:
        groups = [s for s in shapes if s.shape_type == 6 and 1.7 < s.left / IN < 2.0 and s.top > Inches(2)]
        labs = [s for s in shapes if s.name.startswith("TextBox") and s.has_text_frame and 2.2 < s.left / IN < 2.4
                and s.text_frame.text.strip()]
        g_t, l_t = copy.deepcopy(groups[0]._element), copy.deepcopy(labs[0]._element)
        for s in groups + labs:
            s._element.getparent().remove(s._element)
        tree = slide.shapes._spTree
        step = 0.505 if len(entries) <= 8 else 0.36
        for n, label in enumerate(entries):
            y = 2.51 + n * step
            ge, le = copy.deepcopy(g_t), copy.deepcopy(l_t)
            set_xfrm(ge, 1.82, y); set_xfrm(le, 2.3, y + 0.07, w=5.4)
            set_text(ge, f"{n + 1:02d}"); set_text(le, label)
            tree.append(ge); tree.append(le)
        for s in shapes:
            if s.name == "Texto 1":
                set_shape_text(s, intro)
    renumber_ids(slide)


def set_xfrm(el, x, y, w=None):
    xf = el.find(".//" + qn("a:xfrm"))
    off = xf.find(qn("a:off")); off.set("x", str(int(x * IN))); off.set("y", str(int(y * IN)))
    if w:
        xf.find(qn("a:ext")).set("cx", str(int(w * IN)))


def set_text(el, text):
    ts = [t for t in el.iter(qn("a:t")) if t.getparent().getparent().getparent().tag in (qn("p:txBody"),)]
    ts = [t for t in el.iter(qn("a:t"))]
    ts[0].text = text
    for t in ts[1:]:
        t.text = ""


def set_shape_text(shape, text):
    runs = shape.text_frame.paragraphs[0].runs
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


# ---------------------------------------------------------------- composición
def layout_sections(sections, fmt):
    """Reparte los bloques en diapositivas -> lista de dicts(title, items[(x,y,w,h,block)])."""
    out = []
    cw, gap = fmt["colw"], fmt["gap"]
    cur = None

    def new(title):
        nonlocal cur
        cur = dict(title=title, items=[], col=0, y=fmt["top"], sections=1)
        out.append(cur)

    for sec in sections:
        blocks = []
        for b in sec["blocks"]:
            if b[0] == "table":
                ws, hs = table_layout(b[1], fmt, cw)
                blocks.append(("table", b[1], ws, hs))
            else:
                blocks.append(b)
        if fmt["pack"] and cur is not None and cur["col"] == 0 and fmt["bottom"] - cur["y"] > 2.0:
            h2 = fmt["h2"]
            cur["items"].append((fmt["cols"][0], cur["y"] + 0.15, cw, h2 * 1.4 / 72, ("h2", sec["title"])))
            cur["y"] += 0.15 + h2 * 1.4 / 72 + 0.12
            cont_title = sec["title"]
        else:
            new(sec["title"])
            cont_title = sec["title"]
        for b in blocks:
            if b[0] == "table":
                rows, ws, hs = b[1], b[2], b[3]
                k = 1
                while k < len(rows):
                    hdr = hs[0]
                    avail = fmt["bottom"] - cur["y"]
                    take, used = 0, hdr
                    while k + take < len(rows) and used + hs[k + take] <= avail:
                        used += hs[k + take]; take += 1
                    if take == 0:
                        advance(cur, fmt, out, cont_title, new); continue
                    sub = [rows[0]] + rows[k:k + take]
                    cur["items"].append((fmt["cols"][cur["col"]], cur["y"], cw, used, ("table", sub, ws, [hs[0]] + hs[k:k + take])))
                    cur["y"] += used + gap; k += take
                    if k < len(rows):
                        advance(cur, fmt, out, cont_title, new)
                continue
            h = block_height(b, fmt, cw)
            if cur["y"] + h > fmt["bottom"]:
                advance(cur, fmt, out, cont_title, new)
            cur["items"].append((fmt["cols"][cur["col"]], cur["y"], cw, h, b))
            cur["y"] += h + (gap if b[0] != "li" else 0.0)
        cur["y"] += 0.08
    if not fmt["pack"]:
        for sl in out:
            balance(sl, fmt)
    return out


def balance(sl, fmt):
    """Si todo el contenido cabe en la primera columna, lo reparte entre las dos para aprovechar la diapositiva."""
    its = sl["items"]
    if len(fmt["cols"]) < 2 or any(abs(x - fmt["cols"][0]) > 1e-6 for x, *_ in its) or len(its) < 2:
        return
    hs = [h + (fmt["gap"] if b[0] != "li" else 0) for _, _, _, h, b in its]
    if sum(hs) < 2.6:
        return
    best = min(range(1, len(its)), key=lambda k: max(sum(hs[:k]), sum(hs[k:])))
    y = fmt["top"]
    for n, (x, _, w, h, b) in enumerate(its):
        if n == best:
            y = fmt["top"]
        its[n] = (fmt["cols"][1] if n >= best else fmt["cols"][0], y, w, h, b)
        y += hs[n]


def advance(cur, fmt, out, title, new):
    if cur["col"] + 1 < len(fmt["cols"]):
        cur["col"] += 1; cur["y"] = fmt["top"]
    else:
        new(title if title.endswith("(cont.)") else title + " (cont.)")
    # `cur` apunta al nuevo vía cierre en layout_sections
    globals()["_last"] = out[-1]


def draw_slide(prs, proto, spec, fmt):
    sl = new_slide_like(prs, proto, spec["title"], fmt)
    tx, ty = fmt["title_xy"]
    for x, y, w, h, b in spec["items"]:
        k = b[0]
        if k == "h2":
            add_text(sl, x, y, w, h, [(b[1], True, False, False)], fmt["h2"], color=INK)
        elif k == "p":
            add_text(sl, x, y, w, h, b[1], fmt["body"], spc_after=0)
        elif k == "li":
            add_text(sl, x, y, w, h, b[1], fmt["body"], bullet=(b[3] if b[2] else "•"), lvl=b[4])
        elif k == "code":
            add_code(sl, x, y, w, h, b[1], fmt["code"])
        elif k == "table":
            add_table(sl, x, y, b[1], b[2], b[3], fmt["table"])
    renumber_ids(sl)


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for md, b16, bv, o16, ov in DECKS:
        if only and md != only:
            continue
        for fkey, base, out in (("wide", b16, o16), ("tall", bv, ov)):
            n, entries = build_deck(md, S1 / base, HERE / out, fkey)
            print(f"{out}: {n} diapositivas · índice: {entries}")


if __name__ == "__main__":
    main()
