# -*- coding: utf-8 -*-
"""
Render the BHAMA VISION Business Development & Consulting Agreement to an
editable Word (.docx) document using python-docx. Mirrors the PDF in wording
and structure, with matching brand styling: black typography, bright-yellow
section numbers and thin yellow divider lines on a white page.
"""
import os

from docx import Document
from docx.shared import Pt, RGBColor, Cm, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from . import content as C

BLACK = RGBColor(0x11, 0x11, 0x11)
YELLOW = RGBColor(0xF0, 0xEF, 0x23)
GREY = RGBColor(0x77, 0x77, 0x77)
BODY = RGBColor(0x1A, 0x1A, 0x1A)
LIGHT_HEX = "F5F5F2"
YELLOW_HEX = "F0EF23"
LINE_HEX = "E3E3DF"
FONT = "Helvetica"


def _set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def _para_bottom_border(paragraph, hex_color=YELLOW_HEX, size="12"):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)        # eighths of a point
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), hex_color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def _cell_left_border(cell, hex_color=YELLOW_HEX, size="24"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), size)
    left.set(qn("w:space"), "0")
    left.set(qn("w:color"), hex_color)
    borders.append(left)
    tcPr.append(borders)


def _add_rich(paragraph, text, size=9.6, color=BODY, bold_all=False):
    """Add text with **bold** markup parsed into runs."""
    for i, part in enumerate(text.split("**")):
        if not part:
            continue
        run = paragraph.add_run(part)
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.bold = bold_all or (i % 2 == 1)


def _body_para(doc, text, size=9.6, color=BODY, justify=True, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.18
    _add_rich(p, text, size=size, color=color)
    return p


def _bullet(doc, text, size=9.6):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.12
    _add_rich(p, text, size=size, color=BODY)
    return p


def _field_code(run, instr):
    """Insert a Word field (e.g. PAGE / NUMPAGES) into a run."""
    r = run._r
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve")
    instrText.text = instr
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    r.append(b); r.append(instrText); r.append(e)


def _section_heading(doc, num, title):
    # number chip + title in a borderless 2-col table, with a yellow rule.
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    table.columns[0].width = Cm(0.95)
    table.columns[1].width = Cm(15.3)
    chip = table.cell(0, 0)
    _set_cell_bg(chip, YELLOW_HEX)
    cp = chip.paragraphs[0]
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(0)
    cr = cp.add_run("%02d" % num)
    cr.font.name = FONT; cr.font.size = Pt(11); cr.bold = True
    cr.font.color.rgb = BLACK
    tc = table.cell(0, 1)
    tp = tc.paragraphs[0]
    tp.paragraph_format.space_after = Pt(0)
    tp.paragraph_format.space_before = Pt(1)
    # small left indent for the title cell
    tp.paragraph_format.left_indent = Cm(0.25)
    tr = tp.add_run(title)
    tr.font.name = FONT; tr.font.size = Pt(12.5); tr.bold = True
    tr.font.color.rgb = BLACK
    # thin yellow divider under the heading
    rule = doc.add_paragraph()
    rule.paragraph_format.space_before = Pt(3)
    rule.paragraph_format.space_after = Pt(6)
    _para_bottom_border(rule, YELLOW_HEX, "12")


def _callout(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    _set_cell_bg(cell, LIGHT_HEX)
    _cell_left_border(cell, YELLOW_HEX, "24")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(0)
    _add_rich(p, text, size=9.6, color=BLACK)
    # spacing paragraph after
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def _header_footer(section):
    # Header
    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.text = ""
    hp.paragraph_format.tab_stops.add_tab_stop(
        Cm(17.0), alignment=2)  # right tab (2 = RIGHT)
    run = hp.add_run("BHAMA VISION")
    run.font.name = FONT; run.font.size = Pt(10); run.bold = True
    run.font.color.rgb = BLACK
    run2 = hp.add_run("\t" + C.HEADER_NAME)
    run2.font.name = FONT; run2.font.size = Pt(7.5); run2.font.color.rgb = GREY
    _para_bottom_border(hp, YELLOW_HEX, "8")

    # Footer
    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.paragraph_format.tab_stops.add_tab_stop(Cm(8.5), alignment=1)  # center
    fp.paragraph_format.tab_stops.add_tab_stop(Cm(17.0), alignment=2)  # right
    r1 = fp.add_run(
        "BHAMA VISION  \u00b7  Digital Services Firm  \u00b7  Delhi, India")
    r1.font.name = FONT; r1.font.size = Pt(7.5); r1.font.color.rgb = GREY
    r2 = fp.add_run("\tPrivate & Confidential\t")
    r2.font.name = FONT; r2.font.size = Pt(7.5); r2.font.color.rgb = GREY
    r3 = fp.add_run("Page ")
    r3.font.name = FONT; r3.font.size = Pt(7.5); r3.font.color.rgb = GREY
    rpage = fp.add_run(); rpage.font.name = FONT; rpage.font.size = Pt(7.5)
    rpage.font.color.rgb = GREY
    _field_code(rpage, "PAGE")
    r4 = fp.add_run(" of ")
    r4.font.name = FONT; r4.font.size = Pt(7.5); r4.font.color.rgb = GREY
    rtot = fp.add_run(); rtot.font.name = FONT; rtot.font.size = Pt(7.5)
    rtot.font.color.rgb = GREY
    _field_code(rtot, "NUMPAGES")


def _sig_block_cell(cell, heading, fields):
    """fields: list of (label, value_or_None)."""
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_after = Pt(4)
    rh = p0.add_run(heading)
    rh.font.name = FONT; rh.font.size = Pt(10.5); rh.bold = True
    rh.font.color.rgb = BLACK
    for label, value in fields:
        lp = cell.add_paragraph()
        lp.paragraph_format.space_before = Pt(8)
        lp.paragraph_format.space_after = Pt(0)
        lr = lp.add_run(label)
        lr.font.name = FONT; lr.font.size = Pt(8.5); lr.font.color.rgb = GREY
        vp = cell.add_paragraph()
        vp.paragraph_format.space_before = Pt(1)
        vp.paragraph_format.space_after = Pt(0)
        if value:
            vr = vp.add_run(value)
            vr.font.name = FONT; vr.font.size = Pt(10); vr.bold = True
            vr.font.color.rgb = BLACK
            _para_bottom_border(vp, LINE_HEX, "6")
        else:
            vp.add_run(" ")
            _para_bottom_border(vp, "111111", "6")


def build_docx(path):
    doc = Document()

    # Base style
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(9.6)
    normal.font.color.rgb = BODY

    section = doc.sections[0]
    section.page_height = Cm(29.7)
    section.page_width = Cm(21.0)
    section.top_margin = Cm(2.6)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(1.9)
    section.right_margin = Cm(1.9)
    section.header_distance = Cm(1.2)
    section.footer_distance = Cm(1.1)
    _header_footer(section)

    # --- Title block --------------------------------------------------------
    eb = doc.add_paragraph()
    eb.paragraph_format.space_after = Pt(10)
    ebr = eb.add_run("BHAMA VISION   |   DIGITAL SERVICES FIRM")
    ebr.font.name = FONT; ebr.font.size = Pt(8.5); ebr.bold = True
    ebr.font.color.rgb = GREY

    tp = doc.add_paragraph()
    tp.paragraph_format.space_after = Pt(6)
    tr = tp.add_run(C.TITLE)
    tr.font.name = FONT; tr.font.size = Pt(23); tr.bold = True
    tr.font.color.rgb = BLACK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(8)
    sr = sp.add_run(C.SUBTITLE)
    sr.font.name = FONT; sr.font.size = Pt(11.5); sr.font.color.rgb = GREY

    rule = doc.add_paragraph()
    rule.paragraph_format.space_after = Pt(12)
    _para_bottom_border(rule, YELLOW_HEX, "18")

    _body_para(doc, C.PARTIES_INTRO)
    _body_para(doc, C.PARTY_COMPANY)
    andp = doc.add_paragraph()
    andp.paragraph_format.space_after = Pt(6)
    ar = andp.add_run("AND")
    ar.font.name = FONT; ar.font.size = Pt(9.6); ar.bold = True
    ar.font.color.rgb = BLACK
    _body_para(doc, C.PARTY_CONSULTANT)
    _body_para(doc, C.PARTIES_RECITAL, space_after=10)

    # --- Clauses ------------------------------------------------------------
    for i, clause in enumerate(C.CLAUSES, start=1):
        _section_heading(doc, i, clause["title"])
        for kind, payload in clause["blocks"]:
            if kind == "p":
                _body_para(doc, payload)
            elif kind == "bullets":
                for b in payload:
                    _bullet(doc, b)
            elif kind == "callout":
                _callout(doc, payload)
        spacer = doc.add_paragraph()
        spacer.paragraph_format.space_after = Pt(6)

    # --- Signature page -----------------------------------------------------
    doc.add_page_break()
    ebs = doc.add_paragraph()
    ebs.paragraph_format.space_after = Pt(4)
    ebsr = ebs.add_run("EXECUTION & SIGNATURES")
    ebsr.font.name = FONT; ebsr.font.size = Pt(8.5); ebsr.bold = True
    ebsr.font.color.rgb = GREY

    stp = doc.add_paragraph()
    stp.paragraph_format.space_after = Pt(6)
    str_ = stp.add_run("Signatures")
    str_.font.name = FONT; str_.font.size = Pt(23); str_.bold = True
    str_.font.color.rgb = BLACK
    srule = doc.add_paragraph()
    srule.paragraph_format.space_after = Pt(12)
    _para_bottom_border(srule, YELLOW_HEX, "18")

    _body_para(doc, C.EXECUTION_LINE, space_after=12)

    sig = doc.add_table(rows=1, cols=2)
    sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig.columns[0].width = Cm(8.3)
    sig.columns[1].width = Cm(8.3)
    _sig_block_cell(sig.cell(0, 0), "FOR BHAMA VISION", [
        ("Authorised Signatory", None),
        ("Name", None),
        ("Designation", None),
        ("Signature", None),
        ("Date", None),
    ])
    stamp = sig.cell(0, 0).add_paragraph()
    stamp.paragraph_format.space_before = Pt(10)
    str2 = stamp.add_run("Company Stamp (if applicable)")
    str2.font.name = FONT; str2.font.size = Pt(8.5); str2.font.color.rgb = GREY
    _sig_block_cell(sig.cell(0, 1), "CONSULTANT", [
        ("Name", C.CONSULTANT["name"]),
        ("Signature", None),
        ("Date", None),
    ])

    wrule = doc.add_paragraph()
    wrule.paragraph_format.space_before = Pt(18)
    wrule.paragraph_format.space_after = Pt(10)
    _para_bottom_border(wrule, LINE_HEX, "8")
    wp = doc.add_paragraph()
    wp.paragraph_format.space_after = Pt(6)
    wpr = wp.add_run("WITNESSES")
    wpr.font.name = FONT; wpr.font.size = Pt(8.5); wpr.bold = True
    wpr.font.color.rgb = GREY

    wt = doc.add_table(rows=1, cols=2)
    wt.alignment = WD_TABLE_ALIGNMENT.CENTER
    wt.columns[0].width = Cm(8.3)
    wt.columns[1].width = Cm(8.3)
    _sig_block_cell(wt.cell(0, 0), "Witness 1",
                    [("Name", None), ("Address", None), ("Signature", None)])
    _sig_block_cell(wt.cell(0, 1), "Witness 2",
                    [("Name", None), ("Address", None), ("Signature", None)])

    doc.save(path)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "test_agreement.docx")
    build_docx(out)
    print("wrote", out)
