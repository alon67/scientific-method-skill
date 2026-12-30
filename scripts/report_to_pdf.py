#!/usr/bin/env python3
"""Turn a simple Markdown report into a clean, printable, black-and-white PDF.

    python report_to_pdf.py report.md [-o report.pdf] [--paper A4|letter] [--size 10.5]

Needs only reportlab (pip install reportlab). Understands headings (#, ##, ###), paragraphs, **bold**, *italic*, `code`,
[links](url), bullet and numbered lists, tables, and images on their own line: ![Caption](file.png){width=80%}.
"""
import argparse
import html
import os
import re
import sys
from pathlib import Path

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4, letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Image, KeepTogether, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Table, TableStyle
except ImportError:
    sys.exit("reportlab is missing. Install it with: pip install reportlab")

# (regular, bold, italic, bold italic); the first family found is used. They hold the signs that reports need.
FONTS = [
    ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf", "LiberationSans-Italic.ttf", "LiberationSans-BoldItalic.ttf"),
    ("Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf", "Arial Bold Italic.ttf"),
    ("arial.ttf", "arialbd.ttf", "ariali.ttf", "arialbi.ttf"),
    ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans-Oblique.ttf", "DejaVuSans-BoldOblique.ttf"),
]
FONT_FOLDERS = ["/usr/share/fonts", "/usr/local/share/fonts", "~/.fonts", "~/.local/share/fonts", "/Library/Fonts", "/System/Library/Fonts", "~/Library/Fonts", "C:/Windows/Fonts"]
IMAGE = re.compile(r"^!\[(.*?)\]\((.+?)\)(?:\{width=(\d+)%\})?$")
ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def fonts():
    """Register the first complete font family; returns (name, characters it holds or None)."""
    found = {}
    for folder in FONT_FOLDERS:
        for root, _, files in os.walk(os.path.expanduser(folder)):
            for f in files:
                found.setdefault(f, os.path.join(root, f))
    for family in FONTS:
        if all(f in found for f in family):
            for style, f in zip(("", "-B", "-I", "-BI"), family):
                pdfmetrics.registerFont(TTFont("Body" + style, found[f]))
            pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-B", italic="Body-I", boldItalic="Body-BI")
            return "Body", set(pdfmetrics.getFont("Body").face.charToGlyph)
    return "Helvetica", None


def inline(text):
    """Markdown inside a line to reportlab's markup."""
    codes = []

    def keep(m):
        codes.append(html.escape(m.group(1), quote=False))
        return f"\0{len(codes) - 1}\0"
    text = html.escape(re.sub(r"`([^`]+)`", keep, text), quote=False)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<link href="\2"><u>\1</u></link>', text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(\S(?:[^*]*?\S)?)\*(?![\w*])", r"<i>\1</i>", text)
    return re.sub("\0(\\d+)\0", lambda m: f'<font face="Courier">{codes[int(m.group(1))]}</font>', text)


def cells(line):
    return [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def is_rule(line):
    return "-" in line and "|" in line and re.fullmatch(r"[\s|:\-]+", line) is not None


class Report:
    def __init__(self, folder, width, height, size):
        name, self.known = fonts()
        self.folder, self.width, self.height, self.size = folder, width, height, size
        body = ParagraphStyle("body", fontName=name, fontSize=size, leading=size * 1.38, spaceAfter=size * 0.6)
        bold = name + ("-B" if name == "Body" else "-Bold")
        self.styles = {
            "body": body,
            "item": ParagraphStyle("item", parent=body, spaceAfter=size * 0.2),
            1: ParagraphStyle("h1", parent=body, fontName=bold, fontSize=size * 1.6, leading=size * 2, spaceAfter=size * 0.5),
            2: ParagraphStyle("h2", parent=body, fontName=bold, fontSize=size * 1.2, leading=size * 1.55, spaceBefore=size * 0.8, spaceAfter=size * 0.3, keepWithNext=1),
            3: ParagraphStyle("h3", parent=body, fontName=bold, spaceBefore=size * 0.5, spaceAfter=size * 0.2, keepWithNext=1),
            "caption": ParagraphStyle("caption", parent=body, fontSize=size * 0.86, leading=size * 1.15, alignment=TA_CENTER, spaceBefore=3, spaceAfter=size),
            "cell": ParagraphStyle("cell", parent=body, fontSize=size * 0.88, leading=size * 1.16, spaceAfter=0),
            "head": ParagraphStyle("head", parent=body, fontName=bold, fontSize=size * 0.88, leading=size * 1.16, spaceAfter=0),
        }
        self.warnings = []

    def text(self, raw, style):
        if self.known is None:
            missing = {c for c in raw if ord(c) > 255}
        else:
            missing = {c for c in raw if ord(c) not in self.known and not c.isspace()}
        if missing:
            self.warnings.append(f"the font has no sign for {' '.join(sorted(missing))} in: {raw[:60]}")
        return Paragraph(inline(raw), self.styles[style])

    def image(self, caption, target, percent):
        path = self.folder / target
        if not path.exists():
            sys.exit(f"figure not found: {path}")
        w, h = ImageReader(str(path)).getSize()
        width = self.width * int(percent or 90) / 100
        width = min(width, 0.6 * self.height * w / h)
        parts = [Image(str(path), width=width, height=width * h / w)]
        if caption:
            parts.append(self.text(caption, "caption"))
        return KeepTogether(parts)

    def table(self, lines):
        rows = [cells(x) for x in lines if not is_rule(x)]
        n = max(len(r) for r in rows)
        rows = [r + [""] * (n - len(r)) for r in rows]
        plain = [[re.sub(r"[*`]", "", c) for c in r] for r in rows]
        font, size = self.styles["head"].fontName, self.styles["head"].fontSize
        measure = lambda t: pdfmetrics.stringWidth(t, font, size)  # noqa: E731
        # no column is narrower than its longest word; the rest of the width follows the length of the text
        low = [max([measure(w) for r in plain for w in r[j].split()] or [0]) + 11 for j in range(n)]
        want = [max(min(max(measure(r[j]) for r in plain) + 11, 0.62 * self.width), low[j]) for j in range(n)]
        if sum(want) <= self.width:
            widths = want
        elif sum(low) >= self.width:
            widths = [x * self.width / sum(low) for x in low]
            self.warnings.append("a table is too wide for the page: use fewer columns or shorter words")
        else:
            share = (self.width - sum(low)) / (sum(want) - sum(low))
            widths = [a + (b - a) * share for a, b in zip(low, want)]
        t = Table([[self.text(c, "head" if i == 0 else "cell") for c in r] for i, r in enumerate(rows)], colWidths=widths, repeatRows=1, hAlign="LEFT",
                  spaceBefore=self.size * 0.3, spaceAfter=self.size * 0.9)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E6E6E6")), ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
                               ("LINEABOVE", (0, 0), (-1, 0), 0.8, colors.black), ("LINEBELOW", (0, -1), (-1, -1), 0.8, colors.black),
                               ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        return t

    def items(self, lines):
        out, numbered, first = [], None, 1
        for line in lines:
            m = ITEM.match(line)
            if m:
                if numbered is None:
                    numbered = m.group(2)[0].isdigit()
                    first = int(m.group(2)[:-1]) if numbered else 1
                out.append(m.group(3))
            else:
                out[-1] += " " + line.strip()
        flow = [ListItem(self.text(re.sub(r"^\[[ xX]\]\s*", "", t), "item")) for t in out]
        kind = dict(bulletType="1", bulletFormat="%s.", start=first) if numbered else dict(bulletType="bullet", start="\u2022")
        return ListFlowable(flow, leftIndent=16, bulletFontName=self.styles["body"].fontName, bulletFontSize=self.size, spaceAfter=self.size * 0.5, **kind)

    def story(self, source):
        source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
        lines, out, i = source.replace("\r\n", "\n").split("\n"), [], 0
        while i < len(lines):
            line = lines[i].rstrip()
            head = re.match(r"^(#{1,6})\s+(.*)$", line)
            picture = IMAGE.match(line.strip())
            if not line.strip() or re.fullmatch(r"\s*(-{3,}|\*{3,})\s*", line):
                i += 1
            elif head:
                out.append(self.text(head.group(2), min(len(head.group(1)), 3)))
                i += 1
            elif picture:
                out.append(self.image(*picture.groups()))
                i += 1
            elif "|" in line and i + 1 < len(lines) and is_rule(lines[i + 1]):
                j = i
                while j < len(lines) and "|" in lines[j]:
                    j += 1
                out.append(self.table(lines[i:j]))
                i = j
            elif ITEM.match(line):
                j = i
                number = ITEM.match(line).group(2)[0].isdigit()
                while j < len(lines) and lines[j].strip() and (lines[j][0].isspace() if not ITEM.match(lines[j]) else ITEM.match(lines[j]).group(2)[0].isdigit() == number):
                    j += 1
                out.append(self.items(lines[i:j]))
                i = j
            else:
                j = i + 1
                while j < len(lines) and lines[j].strip() and not (lines[j].startswith("#") or ITEM.match(lines[j]) or IMAGE.match(lines[j].strip())
                                                                   or ("|" in lines[j] and j + 1 < len(lines) and is_rule(lines[j + 1]))):
                    j += 1
                out.append(self.text(" ".join(x.strip() for x in lines[i:j]), "body"))
                i = j
        return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("report", type=Path)
    p.add_argument("-o", "--output", type=Path)
    p.add_argument("--paper", choices=("A4", "letter"), default="A4")
    p.add_argument("--size", type=float, default=10.5, help="size of the text in points")
    a = p.parse_args()
    source = a.report.read_text(encoding="utf-8")
    left = re.findall(r"<[A-Za-z][^<>\n]{3,}>", re.sub(r"`[^`]*`|<!--.*?-->|<https?://[^>]+>", "", source, flags=re.S))
    paper, margin = {"A4": A4, "letter": letter}[a.paper], 20 * mm
    r = Report(a.report.resolve().parent, paper[0] - 2 * margin, paper[1] - 2 * margin, a.size)
    out = a.output or a.report.with_suffix(".pdf")
    title = re.search(r"^#\s+(.+)$", source, flags=re.M)

    def footer(canvas, doc):
        canvas.setFont(r.styles["body"].fontName, 8.5)
        canvas.setFillGray(0.4)
        canvas.drawCentredString(paper[0] / 2, 11 * mm, str(doc.page))
    doc = SimpleDocTemplate(str(out), pagesize=paper, leftMargin=margin, rightMargin=margin, topMargin=margin - 6, bottomMargin=margin - 6,
                            title=re.sub(r"[*`]", "", title.group(1)) if title else a.report.stem, author="")
    doc.build(r.story(source), onFirstPage=footer, onLaterPages=footer)
    print(f"{out}: {doc.page} page{'s' if doc.page != 1 else ''}")
    for w in dict.fromkeys(r.warnings):
        print("warning:", w, file=sys.stderr)
    if left:
        print("warning: unfilled template text:", "; ".join(left[:5]), file=sys.stderr)


if __name__ == "__main__":
    main()
