"""Markdown -> compact PDF (via pandoc, python-docx styling, LibreOffice). Used for the Executive Summary (one page) and Decision Log."""
import subprocess, sys, os, tempfile
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
def borders(tbl):
    el = tbl._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top","left","bottom","right","insideH","insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"),"single"); x.set(qn("w:sz"),"4"); x.set(qn("w:color"),"A6A6A6"); b.append(x)
    el.append(b)
def make(md, pdf, body=8.5, margin=1.3, landscape=False):
    out = os.path.dirname(os.path.abspath(pdf)) or "."
    with tempfile.TemporaryDirectory() as t:
        dx = os.path.join(t, "x.docx")
        subprocess.run(["pandoc", md, "-f", "markdown-smart", "-o", dx], check=True)
        doc = Document(dx)
        for s in doc.sections:
            s.left_margin = s.right_margin = Cm(margin); s.top_margin = s.bottom_margin = Cm(margin)
            if landscape: s.page_width, s.page_height = s.page_height, s.page_width
        for st in doc.styles:
            if st.font is not None:
                st.font.name = "Arial"; 
                if st.element.rPr is not None and st.element.rPr.rFonts is not None: st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
        for name, size in (("Normal",body),("Body Text",body),("First Paragraph",body),("Compact",body)):
            if name in [s.name for s in doc.styles]:
                st = doc.styles[name]; st.font.size = Pt(size); st.paragraph_format.space_after = Pt(3); st.paragraph_format.space_before = Pt(0)
        for name, size in (("Heading 1",14),("Heading 2",11)):
            names = {s.name.lower(): s for s in doc.styles}
            if name.lower() in names or name.lower().replace(" ","") in names:
                st = names.get(name.lower()) or names[name.lower().replace(" ","")]; st.font.size = Pt(size); st.font.color.rgb = RGBColor(0x1F,0x38,0x64); st.paragraph_format.space_before = Pt(6); st.paragraph_format.space_after = Pt(3)
        for p in doc.paragraphs:
            for r in p.runs:
                if r.font.size is None: r.font.size = Pt(body)
        for tbl in doc.tables:
            borders(tbl)
            for row in tbl.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        p.paragraph_format.space_after = Pt(0)
                        for r in p.runs: r.font.size = Pt(body-0.5)
        doc.save(dx)
        subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",t,dx], check=True, capture_output=True)
        os.replace(os.path.join(t,"x.pdf"), pdf)
if __name__ == "__main__":
    make("../Executive Summary.md","../Executive Summary.pdf", body=9.5, margin=1.5)
    make("../Decision Log.md","../Decision Log.pdf", body=8.5, margin=1.5, landscape=True)
    print("pdfs written")
