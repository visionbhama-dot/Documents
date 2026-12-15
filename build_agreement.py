# -*- coding: utf-8 -*-
"""
Build all deliverables for the BHAMA VISION Business Development & Consulting
Agreement:

  1. Editable DOCX
  2. Print-ready PDF
  3. High-quality JPG image per page
  4. A ZIP archive of the JPG pages

Also writes an external verification note (outside the agreement itself).

    python3 build_agreement.py

Outputs go to: output/Bhama-Vision-Agreement/
"""
import os
import glob
import zipfile

import fitz  # PyMuPDF

from agreement.build_pdf import build_pdf
from agreement.build_docx import build_docx

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "output", "Bhama-Vision-Agreement")
JPG_DIR = os.path.join(OUT_DIR, "jpg")

BASENAME = "BHAMA-VISION_Business-Development-Consulting-Agreement"

NOTE = """\
BHAMA VISION - Business Development & Consulting Agreement
Verification notes (external - NOT part of the agreement)
==========================================================

Please review and verify the following before the agreement is signed:

1. CONSULTANT PIN CODE
   The consultant's address was recorded exactly as supplied:
       V-16 Silver Oak Prive, Rajarhat Main Road, Kolkata, 7000136
   Indian PIN codes are normally six digits. "7000136" has seven digits
   (Kolkata Rajarhat is commonly 700135 / 700136). This was intentionally
   left unchanged. Please confirm the correct PIN code and update the
   agreement before signing.

2. AUTHORISED SIGNATORY
   The authorised signatory's name and designation for BHAMA VISION are
   left as fillable fields by design - fill them in before signing.

3. EFFECTIVE DATE
   The agreement commences on the signing date; fill the day/month/year on
   page 1 and in the signature block.

4. COMMISSION PERCENTAGE
   No commission percentage is stated. It is to be agreed in writing in a
   separate signed commercial annexure, as described in the agreement.

5. LEGAL REVIEW
   This is a professionally prepared draft. It is not legally certified or
   guaranteed enforceable. Have it reviewed by an Indian legal professional
   before execution.
"""


def render_jpgs(pdf_path, jpg_dir, dpi=200):
    os.makedirs(jpg_dir, exist_ok=True)
    for old in glob.glob(os.path.join(jpg_dir, "*.jpg")):
        os.remove(old)
    doc = fitz.open(pdf_path)
    zoom = dpi / 72.0
    matrix = fitz.Matrix(zoom, zoom)
    paths = []
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        out = os.path.join(jpg_dir, "page-%02d.jpg" % i)
        pix.save(out, jpg_quality=92)
        paths.append(out)
    doc.close()
    return paths


def make_zip(jpg_paths, zip_path):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in jpg_paths:
            zf.write(p, arcname=os.path.join("jpg", os.path.basename(p)))
    return zip_path


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    pdf_path = os.path.join(OUT_DIR, BASENAME + ".pdf")
    docx_path = os.path.join(OUT_DIR, BASENAME + ".docx")
    zip_path = os.path.join(OUT_DIR, "BHAMA-VISION_Agreement_JPG_Pages.zip")
    note_path = os.path.join(OUT_DIR, "READ-BEFORE-SIGNING.txt")

    build_pdf(pdf_path)
    build_docx(docx_path)
    jpgs = render_jpgs(pdf_path, JPG_DIR)
    make_zip(jpgs, zip_path)
    with open(note_path, "w", encoding="utf-8") as fh:
        fh.write(NOTE)

    print("PDF  :", pdf_path)
    print("DOCX :", docx_path)
    print("JPGs :", len(jpgs), "pages in", JPG_DIR)
    print("ZIP  :", zip_path)
    print("NOTE :", note_path)
    return jpgs


if __name__ == "__main__":
    main()
