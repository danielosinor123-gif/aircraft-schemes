"""Render the 1-page summary (00_READ_ME_FIRST.md) into a clean PDF for email attachment."""
import re, os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

SRC = os.path.join(os.path.dirname(__file__), "paper", "..",
                   os.environ.get("SUMMARY_MD", "README"))
# default source: the Downloads packet copy if present, else repo paper copy
candidates = [
    os.path.expandvars(r"%USERPROFILE%\Downloads\quantum-lattice-paper\00_READ_ME_FIRST.md"),
    os.path.join(os.path.dirname(__file__), "paper", "00_READ_ME_FIRST.md"),
]
src = next((p for p in candidates if os.path.exists(p)), None)
if not src:
    raise SystemExit("summary md not found")
out = os.path.expandvars(r"%USERPROFILE%\Downloads\quantum-lattice-paper\quantum-lattice-1page-summary.pdf")

# --- register a Unicode font (Calibri on Windows) ---
fonts = [("reg", "arial.ttf"), ("bold", "arialbd.ttf"),
         ("ital", "ariali.ttf"), ("boldital", "arialbi.ttf")]
reg, bold, ital, boldital = "Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique"
winfonts = r"C:\Windows\Fonts"
try:
    for name, fn in fonts:
        p = os.path.join(winfonts, fn)
        if os.path.exists(p):
            pdfmetrics.registerFont(TTFont(name, p))
    pdfmetrics.registerFontFamily("reg", normal="reg", bold="bold", italic="ital", boldItalic="boldital")
    reg, bold, ital, boldital = "reg", "bold", "ital", "boldital"
except Exception as e:
    print("font fallback to Helvetica:", e)

def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"`([^`]+?)`", r'<font face="Courier">\1</font>', t)
    return t

title_st = ParagraphStyle("t", fontName=bold, fontSize=17, leading=21, spaceAfter=4, textColor=colors.HexColor("#111111"))
sub_st   = ParagraphStyle("s", fontName=ital, fontSize=9.5, leading=12, spaceAfter=8, textColor=colors.HexColor("#555555"))
h2_st    = ParagraphStyle("h2", fontName=bold, fontSize=12, leading=15, spaceBefore=9, spaceAfter=3, textColor=colors.HexColor("#0b3d63"))
h3_st    = ParagraphStyle("h3", fontName=bold, fontSize=10.5, leading=13, spaceBefore=6, spaceAfter=2)
body_st  = ParagraphStyle("b", fontName=reg, fontSize=9.5, leading=12.6, spaceAfter=4, alignment=TA_LEFT)
bullet_st= ParagraphStyle("bu", fontName=reg, fontSize=9.5, leading=12.6, leftIndent=14, bulletIndent=4, spaceAfter=2)
quote_st = ParagraphStyle("q", fontName=ital, fontSize=9.5, leading=12.6, leftIndent=16, rightIndent=8,
                          spaceBefore=3, spaceAfter=5, textColor=colors.HexColor("#222222"),
                          borderColor=colors.HexColor("#0b3d63"), borderWidth=0)
mono_st  = ParagraphStyle("m", fontName="Courier", fontSize=8, leading=10, leftIndent=8, spaceAfter=1)

story = []
lines = open(src, encoding="utf-8").read().splitlines()
i = 0
first_h1 = True
while i < len(lines):
    ln = lines[i].rstrip()
    if ln.startswith("# "):
        story.append(Paragraph(inline(ln[2:]), title_st if first_h1 else h2_st)); first_h1 = False
    elif ln.startswith("## "):
        story.append(Paragraph(inline(ln[3:]), h2_st))
    elif ln.startswith("### "):
        story.append(Paragraph(inline(ln[4:]), h3_st))
    elif ln.startswith("> "):
        story.append(Paragraph(inline(ln[2:]), quote_st))
    elif ln.startswith("*") and ln.endswith("*") and not ln.startswith("**"):
        story.append(Paragraph(inline(ln.strip("*")), sub_st))
    elif ln.startswith("|"):
        story.append(Paragraph(inline(ln), mono_st))
    elif ln.startswith("- ") or ln.startswith("* "):
        story.append(Paragraph(inline(ln[2:]), bullet_st, bulletText="\u2022"))
    elif ln.strip() == "":
        story.append(Spacer(1, 3))
    elif ln.strip() in ("---", "***"):
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#bbbbbb"), spaceBefore=4, spaceAfter=4))
    else:
        story.append(Paragraph(inline(ln), body_st))
    i += 1

doc = SimpleDocTemplate(out, pagesize=letter,
                        leftMargin=0.8*inch, rightMargin=0.8*inch,
                        topMargin=0.7*inch, bottomMargin=0.7*inch,
                        title="A Room-Temperature All-Optical Protected Qubit Lattice",
                        author="Daniel Osinor")
doc.build(story)
print("PDF written:", out)
