"""
Bhama Vision - build the furniture showcase website (2,900) quotation PDF.

Reuses the existing quotation renderer in `build_quotes.py` but drives it
with the content in `furniture_showcase_quote.py`, so the branded look
stays 100% consistent with the other quotations.

    python3 build_furniture_showcase_quote.py

Output is written to `output/`.
"""
import build_quotes
import furniture_showcase_quote

# Swap the content module the renderer reads from, then build as usual.
build_quotes.data = furniture_showcase_quote

if __name__ == "__main__":
    build_quotes.build()
