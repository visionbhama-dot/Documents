# -*- coding: utf-8 -*-
"""
Render the BHAMA VISION Business Development & Consulting Agreement to a
print-ready A4 PDF using reportlab. Premium, minimal corporate styling:
white background, deep-black typography, bright-yellow accents and thin
divider lines. Uses the built-in Helvetica family (clean sans-serif) so no
external font files are required.
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, KeepTogether, PageBreak, Flowable,
)
from reportlab.pdfgen import canvas

from . import content as C

# --- Palette ---------------------------------------------------------------
BLACK = HexColor(C.BRAND["black"])
YELLOW = HexColor(C.BRAND["yellow"])
GREY = HexColor(C.BRAND["grey"])
LIGHT = HexColor(C.BRAND["light"])
LINEGREY = HexColor(C.BRAND["line_grey"])
BODY = HexColor(C.BRAND["body"])
WHITE = HexColor("#FFFFFF")

PAGE_W, PAGE_H = A4
L_MARGIN = R_MARGIN = 52
TOP_MARGIN = 72
BOT_MARGIN = 56
CONTENT_W = PAGE_W - L_MARGIN - R_MARGIN


def rich(text):
    """Convert **bold** markup to reportlab <b> markup."""
    out = []
    bold = False
    for i, part in enumerate(text.split("**")):
        if i % 2 == 1:
            out.append("<b>%s</b>" % part)
        else:
            out.append(part)
    return "".join(out)


# --- Styles -----------------------------------------------------------------
S = {
    "title": ParagraphStyle(
        "title", fontName="Helvetica-Bold", fontSize=25, leading=29,
        textColor=BLACK, spaceBefore=0, spaceAfter=0),
    "subtitle": ParagraphStyle(
        "subtitle", fontName="Helvetica", fontSize=11.5, leading=15,
        textColor=GREY),
    "eyebrow": ParagraphStyle(
        "eyebrow", fontName="Helvetica-Bold", fontSize=8.5, leading=11,
        textColor=GREY, tracking=0),
    "body": ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.5, leading=13.1,
        textColor=BODY, alignment=TA_JUSTIFY, spaceAfter=4.5),
    "bullet": ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=9.5, leading=12.8,
        textColor=BODY, alignment=TA_JUSTIFY, leftIndent=16,
        bulletIndent=2, spaceAfter=2),
    "sec_title": ParagraphStyle(
        "sec_title", fontName="Helvetica-Bold", fontSize=12.5, leading=15,
        textColor=BLACK),
    "chip": ParagraphStyle(
        "chip", fontName="Helvetica-Bold", fontSize=11, leading=13,
        textColor=BLACK, alignment=1),
    "callout": ParagraphStyle(
        "callout", fontName="Helvetica", fontSize=9.6, leading=14.4,
        textColor=BLACK, alignment=TA_JUSTIFY),
    "party_label": ParagraphStyle(
        "party_label", fontName="Helvetica-Bold", fontSize=8, leading=11,
        textColor=GREY),
    "sig_head": ParagraphStyle(
        "sig_head", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
        textColor=BLACK),
    "sig_label": ParagraphStyle(
        "sig_label", fontName="Helvetica", fontSize=8.5, leading=11,
        textColor=GREY),
    "sig_value": ParagraphStyle(
        "sig_value", fontName="Helvetica-Bold", fontSize=10, leading=13,
        textColor=BLACK),
    "small": ParagraphStyle(
        "small", fontName="Helvetica", fontSize=8.5, leading=12,
        textColor=GREY),
}


class HR(Flowable):
    """A thin horizontal rule."""
    def __init__(self, width, color=YELLOW, thickness=1.4, space_before=0,
                 space_after=0):
        super().__init__()
        self.width = width
        self.color = color
        self.thickness = thickness
        self.space_before = space_before
        self.space_after = space_after
        self.height = thickness + space_before + space_after

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        y = self.space_after
        self.canv.line(0, y, self.width, y)


def section_heading(num, title):
    """Yellow number chip + black title + thin yellow underline."""
    chip = Table(
        [[Paragraph("%02d" % num, S["chip"])]],
        colWidths=[26], rowHeights=[22],
    )
    chip.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), YELLOW),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))
    head = Table(
        [[chip, Paragraph(title, S["sec_title"])]],
        colWidths=[26, CONTENT_W - 26],
    )
    head.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("LEFTPADDING", (1, 0), (1, 0), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return [head, Spacer(1, 4), HR(CONTENT_W, YELLOW, 1.2, 0, 0),
            Spacer(1, 5)]


def callout(text):
    cell = Paragraph(rich(text), S["callout"])
    t = Table([[cell]], colWidths=[CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("LINEBEFORE", (0, 0), (0, -1), 3, YELLOW),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


def clause_flowables(num, clause):
    flow = []
    flow += section_heading(num, clause["title"])
    for kind, payload in clause["blocks"]:
        if kind == "p":
            flow.append(Paragraph(rich(payload), S["body"]))
        elif kind == "bullets":
            for b in payload:
                flow.append(Paragraph(rich(b), S["bullet"], bulletText="\u2013"))
            flow.append(Spacer(1, 2))
        elif kind == "callout":
            flow.append(Spacer(1, 1))
            flow.append(callout(payload))
            flow.append(Spacer(1, 5))
    flow.append(Spacer(1, 7))
    # Keep the heading with at least its first paragraph.
    head = flow[:4]
    rest = flow[4:]
    return [KeepTogether(head + rest[:1])] + rest[1:]


def sig_field_table(fields, width):
    """fields: list of (label, value_or_None). Blank lines where value None."""
    rows = []
    styles = [
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]
    r = 0
    for label, value in fields:
        rows.append([Paragraph(label, S["sig_label"])])
        styles += [("TOPPADDING", (0, r), (0, r), 10),
                   ("BOTTOMPADDING", (0, r), (0, r), 2)]
        r += 1
        if value:
            rows.append([Paragraph(value, S["sig_value"])])
            styles += [("TOPPADDING", (0, r), (0, r), 0),
                       ("BOTTOMPADDING", (0, r), (0, r), 2),
                       ("LINEBELOW", (0, r), (0, r), 0.7, LINEGREY)]
        else:
            rows.append([Spacer(1, 2)])
            styles += [("TOPPADDING", (0, r), (0, r), 12),
                       ("BOTTOMPADDING", (0, r), (0, r), 2),
                       ("LINEBELOW", (0, r), (0, r), 0.7, BLACK)]
        r += 1
    t = Table(rows, colWidths=[width])
    t.setStyle(TableStyle(styles))
    return t


def signature_section():
    heading = [Paragraph("Execution &amp; Signatures", S["sec_title"]),
               Spacer(1, 5), HR(CONTENT_W, YELLOW, 1.4), Spacer(1, 10),
               Paragraph(rich(C.EXECUTION_LINE), S["body"]),
               Spacer(1, 14)]
    flow = [Spacer(1, 16)]

    col_w = (CONTENT_W - 30) / 2.0
    left = [Paragraph("FOR BHAMA VISION", S["sig_head"]), Spacer(1, 2),
            sig_field_table([
                ("Authorised Signatory", None),
                ("Name", None),
                ("Designation", None),
                ("Signature", None),
                ("Date", None),
            ], col_w),
            Spacer(1, 10),
            Paragraph("Company Stamp (if applicable)", S["sig_label"])]
    right = [Paragraph("CONSULTANT", S["sig_head"]), Spacer(1, 2),
             sig_field_table([
                 ("Name", C.CONSULTANT["name"]),
                 ("Signature", None),
                 ("Date", None),
             ], col_w)]

    two = Table([[left, right]], colWidths=[col_w, col_w])
    two.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("LEFTPADDING", (1, 0), (1, 0), 30),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))

    w1 = [Paragraph("Witness 1", S["sig_head"]), Spacer(1, 2),
          sig_field_table([("Name", None), ("Address", None),
                           ("Signature", None)], col_w)]
    w2 = [Paragraph("Witness 2", S["sig_head"]), Spacer(1, 2),
          sig_field_table([("Name", None), ("Address", None),
                           ("Signature", None)], col_w)]
    wt = Table([[w1, w2]], colWidths=[col_w, col_w])
    wt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("LEFTPADDING", (1, 0), (1, 0), 30),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))

    # Keep the signatory block together, and the witness block together,
    # so neither splits awkwardly across a page boundary.
    signatory_group = KeepTogether(heading + [two])
    witness_group = KeepTogether([
        Spacer(1, 24), HR(CONTENT_W, LINEGREY, 0.8), Spacer(1, 12),
        Paragraph("WITNESSES", S["eyebrow"]), Spacer(1, 8), wt,
    ])
    flow.append(signatory_group)
    flow.append(witness_group)
    return flow


def title_block():
    flow = []
    flow.append(Spacer(1, 2))
    flow.append(Paragraph("BHAMA VISION &nbsp;|&nbsp; DIGITAL SERVICES FIRM",
                          S["eyebrow"]))
    flow.append(Spacer(1, 10))
    flow.append(Paragraph(C.TITLE, S["title"]))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph(C.SUBTITLE, S["subtitle"]))
    flow.append(Spacer(1, 10))
    flow.append(HR(CONTENT_W, YELLOW, 2.0))
    flow.append(Spacer(1, 12))
    flow.append(Paragraph(rich(C.PARTIES_INTRO), S["body"]))
    flow.append(Spacer(1, 3))
    flow.append(Paragraph(rich(C.PARTY_COMPANY), S["body"]))
    flow.append(Paragraph("AND", ParagraphStyle(
        "and", parent=S["body"], fontName="Helvetica-Bold",
        alignment=0, spaceAfter=6, textColor=BLACK)))
    flow.append(Paragraph(rich(C.PARTY_CONSULTANT), S["body"]))
    flow.append(Spacer(1, 1))
    flow.append(Paragraph(rich(C.PARTIES_RECITAL), S["body"]))
    flow.append(Spacer(1, 10))
    return flow


# --- Header / footer canvas -------------------------------------------------
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for i, state in enumerate(self._saved, start=1):
            self.__dict__.update(state)
            self._draw_chrome(i, total)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def _draw_chrome(self, page, total):
        # Header -------------------------------------------------------------
        top_y = PAGE_H - 46
        self.setFillColor(YELLOW)
        self.rect(L_MARGIN, top_y - 1, 8, 8, stroke=0, fill=1)
        self.setFillColor(BLACK)
        self.setFont("Helvetica-Bold", 10)
        self.drawString(L_MARGIN + 14, top_y, "BHAMA VISION")
        self.setFillColor(GREY)
        self.setFont("Helvetica", 7.5)
        self.drawRightString(PAGE_W - R_MARGIN, top_y + 0.5, C.HEADER_NAME)
        self.setStrokeColor(YELLOW)
        self.setLineWidth(1.0)
        self.line(L_MARGIN, top_y - 8, PAGE_W - R_MARGIN, top_y - 8)

        # Footer -------------------------------------------------------------
        foot_y = 40
        self.setStrokeColor(LINEGREY)
        self.setLineWidth(0.8)
        self.line(L_MARGIN, foot_y + 10, PAGE_W - R_MARGIN, foot_y + 10)
        self.setFillColor(YELLOW)
        self.rect(L_MARGIN, foot_y + 9, 8, 2, stroke=0, fill=1)
        self.setFillColor(GREY)
        self.setFont("Helvetica", 7.5)
        self.drawString(
            L_MARGIN, foot_y,
            "BHAMA VISION  \u00b7  Digital Services Firm  \u00b7  Delhi, India")
        self.drawCentredString(PAGE_W / 2.0, foot_y, "Private & Confidential")
        self.drawRightString(PAGE_W - R_MARGIN, foot_y,
                             "Page %d of %d" % (page, total))


def build_pdf(path):
    doc = BaseDocTemplate(
        path, pagesize=A4,
        leftMargin=L_MARGIN, rightMargin=R_MARGIN,
        topMargin=TOP_MARGIN, bottomMargin=BOT_MARGIN,
        title="BHAMA VISION - Business Development & Consulting Agreement",
        author="BHAMA VISION",
    )
    frame = Frame(L_MARGIN, BOT_MARGIN, CONTENT_W,
                  PAGE_H - TOP_MARGIN - BOT_MARGIN, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0,
                  bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])

    story = []
    story += title_block()
    for i, clause in enumerate(C.CLAUSES, start=1):
        story += clause_flowables(i, clause)
    story += signature_section()

    doc.build(story, canvasmaker=NumberedCanvas)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "test_agreement.pdf")
    build_pdf(out)
    print("wrote", out)
