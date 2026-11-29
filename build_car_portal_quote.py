"""
Bhama Vision - build the car portal website (6,400) quotation PDF.

Reuses the existing quotation renderer in `build_quotes.py` but drives it
with the content in `car_portal_quote.py`, so the branded look stays 100%
consistent with the other quotations.

    python3 build_car_portal_quote.py

Output is written to `output/`.
"""
import build_quotes
import car_portal_quote

# Swap the content module the renderer reads from, then build as usual.
build_quotes.data = car_portal_quote

if __name__ == "__main__":
    build_quotes.build()
