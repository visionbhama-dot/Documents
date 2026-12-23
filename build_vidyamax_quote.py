"""
Bhama Vision - build the VidyaMax website (999) quotation PDF.

Reuses the existing quotation renderer in `build_quotes.py` but drives it
with the content in `vidyamax_quote.py`, so the branded look stays 100%
consistent with the other quotations.

    python3 build_vidyamax_quote.py

Output is written to `output/`.
"""
import os

import build_quotes
import vidyamax_quote

# Swap the content module the renderer reads from, then build as usual.
build_quotes.data = vidyamax_quote

# Fall back to the repo's bundled Noto fonts if the system font dir is absent,
# so the PDF builds on any host (same fonts the web app ships with).
if not os.path.isdir(build_quotes.FONT_DIR):
    build_quotes.FONT_DIR = os.path.join(build_quotes.ASSETS, "fonts")

if __name__ == "__main__":
    build_quotes.build()
