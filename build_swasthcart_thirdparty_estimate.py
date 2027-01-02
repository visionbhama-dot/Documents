# -*- coding: utf-8 -*-
"""
Bhama Vision - SwasthCart: single-page third-party / API cost estimate.

A one-page A4 estimate listing only the third-party services and APIs needed
to run SwasthCart (accounts opened in SwasthCart's name and paid to the
providers directly). These are NOT part of the development price. Figures are
indicative at the time of quoting and exclude GST unless stated.

    python3 build_swasthcart_thirdparty_estimate.py

Output: output/BV-EST-SwasthCart_Third-Party-Estimate.pdf
Uses built-in Helvetica (so "Rs" / "US$" are used instead of the rupee glyph).
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, Flowable,
)

BLACK = HexColor("#111111")
YELLOW = HexColor("#F0E40A")
GREY = HexColor("#6E6E6E")
LIGHT = HexColor("#F6F6F4")
LINE = HexColor("#E3E3DF")
BODY = HexColor("#1A1A1A")

PAGE_W, PAGE_H = A4
LM = RM = 42
TM = 66
BM = 52
CW = PAGE_W - LM - RM

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output", "BV-EST-SwasthCart_Third-Party-Estimate.pdf")

S = {
    "title": ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=16,
                            leading=19, textColor=BLACK),
    "sub": ParagraphStyle("s", fontName="Helvetica", fontSize=8.5,
                          leading=11.5, textColor=GREY),
    "intro": ParagraphStyle("i", fontName="Helvetica", fontSize=7.8,
                            leading=10.6, textColor=BODY),
    "sec": ParagraphStyle("sec", fontName="Helvetica-Bold", fontSize=9.2,
                          leading=11, textColor=BLACK),
    "item": ParagraphStyle("it", fontName="Helvetica", fontSize=7.8,
                           leading=10.2, textColor=BODY),
    "itemb": ParagraphStyle("itb", fontName="Helvetica-Bold", fontSize=7.8,
                            leading=10.2, textColor=BLACK),
    "cost": ParagraphStyle("c", fontName="Helvetica-Bold", fontSize=7.8,
                           leading=10.2, textColor=BLACK, alignment=TA_RIGHT),
    "costg": ParagraphStyle("cg", fontName="Helvetica", fontSize=7.8,
                            leading=10.2, textColor=GREY, alignment=TA_RIGHT),
    "note": ParagraphStyle("n", fontName="Helvetica", fontSize=7.3,
                           leading=10, textColor=GREY),
}


class HR(Flowable):
    def __init__(self, w, color=YELLOW, t=1.2):
        super().__init__()
        self.w, self.color, self.t = w, color, t
        self.height = t

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.t)
        self.canv.line(0, 0, self.w, 0)


def section(title):
    t = Table([[Paragraph(title, S["sec"])]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("LINEBEFORE", (0, 0), (0, -1), 2.5, YELLOW),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def cost_table(rows):
    """rows: list of (item_text, cost_text). Cost grey if it starts with '~'."""
    data = []
    for item, cost in rows:
        cstyle = S["costg"] if cost.strip().startswith(("~", "Usage", "Free")) else S["cost"]
        data.append([Paragraph(item, S["item"]), Paragraph(cost, cstyle)])
    t = Table(data, colWidths=[CW * 0.70, CW * 0.30])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (1, 0), (1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINE),
    ]))
    return t


def chrome(canvas, doc):
    # Header
    y = PAGE_H - 40
    canvas.setFillColor(YELLOW)
    canvas.rect(LM, y - 1, 8, 8, stroke=0, fill=1)
    canvas.setFillColor(BLACK)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(LM + 13, y, "BHAMA VISION")
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawRightString(PAGE_W - RM, y + 0.5,
                           "Third-Party / API Estimate  \u00b7  SwasthCart")
    canvas.setStrokeColor(YELLOW)
    canvas.setLineWidth(1.0)
    canvas.line(LM, y - 8, PAGE_W - RM, y - 8)
    # Footer
    fy = 36
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.7)
    canvas.line(LM, fy + 10, PAGE_W - RM, fy + 10)
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 7)
    canvas.drawString(LM, fy, "Bhama Vision  \u00b7  info@bhamavision.com  \u00b7  +91 88606 40250")
    canvas.drawRightString(PAGE_W - RM, fy, "Indicative estimate  \u00b7  Page 1 of 1")


def build():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                          topMargin=TM, bottomMargin=BM,
                          title="SwasthCart - Third-Party / API Estimate",
                          author="Bhama Vision")
    frame = Frame(LM, BM, CW, PAGE_H - TM - BM, leftPadding=0, rightPadding=0,
                  topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="m", frames=[frame], onPage=chrome)])

    story = []
    story.append(Paragraph("SwasthCart &mdash; Third-Party Services &amp; API Estimate", S["title"]))
    story.append(Spacer(1, 3))
    story.append(Paragraph(
        "Companion to the SwasthCart development quotation. These third-party "
        "services and APIs are <b>not part of the development price</b>. We set "
        "up and connect each one, but the accounts are opened in "
        "SwasthCart&rsquo;s name and paid to the providers directly. Figures are "
        "indicative at the time of quoting, exclude GST unless stated, and may "
        "change.", S["sub"]))
    story.append(Spacer(1, 7))
    story.append(HR(CW, YELLOW, 1.4))
    story.append(Spacer(1, 8))

    story.append(section("A.  One-time &amp; yearly"))
    story.append(Spacer(1, 4))
    story.append(cost_table([
        ("<b>D-U-N-S number</b> (Dun &amp; Bradstreet) &ndash; needed for app-store "
         "organisation accounts; can take up to 30 days, so apply first",
         "Free"),
        ("<b>Google Play</b> developer account (organisation) &ndash; one-time",
         "US$25 (~Rs 2,200)"),
        ("<b>Apple Developer Program</b> (organisation) &ndash; yearly",
         "Rs 8,700 / yr (US$99)"),
        ("<b>SMS DLT registration</b> (TRAI) &ndash; required before any business "
         "SMS / OTP; one-time",
         "~Rs 5,900 (incl. GST)"),
        ("<b>Domain name</b> for website &amp; app links &ndash; yearly",
         "~Rs 800&ndash;1,500 / yr"),
    ]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>Indicative first-year one-time &amp; yearly total:</b> about "
        "Rs 17,000&ndash;18,500 (D-U-N-S free).", S["note"]))
    story.append(Spacer(1, 9))

    story.append(section("B.  Monthly &amp; usage-based (grow with customers &amp; bookings)"))
    story.append(Spacer(1, 4))
    story.append(cost_table([
        ("<b>Cloud server, database, file storage &amp; backups</b> (DigitalOcean "
         "or AWS) &ndash; at launch, rises with traffic",
         "~Rs 5,000&ndash;8,000 / mo"),
        ("<b>Payment gateway</b> (Razorpay / Cashfree) &ndash; no setup or yearly "
         "fee; 3% for Amex / international / EMI / corporate cards",
         "2% + GST / payment"),
        ("<b>SMS</b> for OTPs &amp; alerts (MSG91 or similar) &ndash; cheaper at "
         "higher volume",
         "~Rs 0.16&ndash;0.25 / SMS"),
        ("<b>Maps</b> &ndash; address search, distance, routes &amp; live tracking "
         "(Google Maps Platform / Ola Maps); free monthly quota, then per 1,000 "
         "calls",
         "Usage (free tier + per 1k)"),
        ("<b>Video consultations</b> (Agora / ZEGOCLOUD) &ndash; 10,000 free min / "
         "mo, then US$3.99 / 1,000 HD min per participant (~Rs 11 per 15-min "
         "2-person call)",
         "Usage (10k free / mo)"),
        ("<b>AI health bot</b> (Google Gemini / OpenAI) &ndash; billed by usage; "
         "Gemini 2.5 Flash roughly Rs 0.10&ndash;0.50 per reply",
         "Usage-based"),
        ("<b>Transactional email</b> (Amazon SES / Brevo)",
         "~US$0.10 / 1,000 emails"),
        ("<b>Push notifications</b> (Firebase Cloud Messaging)",
         "Free"),
    ]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>Indicative monthly at launch:</b> about Rs 6,000&ndash;12,000 / month "
        "at low volume (mainly the cloud server plus light SMS / maps / video / "
        "AI / email usage) &mdash; <b>plus</b> the payment-gateway percentage, which "
        "scales with your sales. Usage costs rise as customers and bookings grow.",
        S["note"]))
    story.append(Spacer(1, 9))

    story.append(section("C.  Optional services (can be added later, quoted separately)"))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Each has its own third-party fee: &nbsp;<b>WhatsApp Business API</b> for "
        "order / appointment updates (Meta per-message + provider fee) &nbsp;&bull;&nbsp; "
        "<b>Masked calling</b> so customers &amp; partners don&rsquo;t see each "
        "other&rsquo;s numbers (e.g. Exotel) &nbsp;&bull;&nbsp; <b>Pharmacy ERP stock / "
        "price sync</b> (e.g. Marg) &nbsp;&bull;&nbsp; <b>Ready-made medicine database</b> "
        "(salts, prices, images) from a data provider &nbsp;&bull;&nbsp; <b>Partner lab "
        "APIs</b> (e.g. Thyrocare) for automatic booking &amp; report sync.",
        S["item"]))
    story.append(Spacer(1, 9))
    story.append(HR(CW, LINE, 0.7))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Licences &amp; compliance (drug licence &amp; registered pharmacist, NMC / "
        "State Medical Council doctor registration, DPDP Act 2023 consent &amp; "
        "data-deletion, health-app store declarations) are the client&rsquo;s "
        "responsibility; the platform is built to support them. Prices are "
        "indicative and set by the third-party providers, not by Bhama Vision.",
        S["note"]))

    doc.build(story)
    return OUT


if __name__ == "__main__":
    p = build()
    print("wrote", p)
