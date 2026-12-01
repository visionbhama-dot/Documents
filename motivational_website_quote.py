"""
Bhama Vision - motivational website quotation content.

A clean, inspiring informative website (basic pages) for a motivational
speaker / coach - design & development only. Hosting is on a free tier; the
domain is arranged by the client (not included). Reuses the Bhama Vision
quotation renderer:

    python3 build_motivational_website_quote.py

Edit price, features, client or terms below, then re-run.
"""

# Page count covered by this package - repeated in the included list, the
# subtitle, the summary and the terms so the fixed price is unambiguous.
MAX_PAGES = 5

# ---------------------------------------------------------------------------
# Company details (shown on the header + footers).
# ---------------------------------------------------------------------------
COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

# Client the quotation is prepared for.
CLIENT = {
    "name": "Prospective Client",
    "company": "Confidential",
    "note": "Motivational website (basic {} pages) - design & development".format(MAX_PAGES),
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, inspiring motivational website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About, Programs / Talks, Gallery & Contact",
        "Modern layout matched to your brand colours & photo",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Social media links (YouTube, Instagram, etc.)",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - page titles, favicon & fast-loading images",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, photos & videos (provided by the client)",
        "Backend / admin panel (this is a website-only package)",
        "Online payments / event ticketing / course platform",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-079",
        "package": "Motivational Website",
        "title": "Motivational Website",
        "subtitle": "Basic {}-page motivational website - design & development only".format(MAX_PAGES),
        "price": 3000,
        "price_note": "one-time (design & development)",
        "timeline": "4-6 working days",
        "summary": (
            "A clean, inspiring website that puts your message and personal "
            "brand online quickly and affordably. You get up to "
            + str(MAX_PAGES) + " pages - a Home page that introduces you and "
            "your mission, an About page that tells your story and builds "
            "trust, a Programs / Talks page setting out your sessions and "
            "topics, a Gallery to showcase photos and video highlights, and a "
            "Contact page with an enquiry form. Visitors can reach you in one "
            "tap through a WhatsApp chat button, a click-to-call link or the "
            "contact form, which delivers straight to your email, and your "
            "social channels are linked throughout. The design is modern, "
            "matched to your brand colours and photo, and fully responsive on "
            "mobile, tablet and desktop. Hosting is on a free tier; the "
            "domain is arranged by you and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Pages we will design & develop",
                "items": [
                    "Home - introduction to you and your mission with a clear "
                    "call-to-action",
                    "About - your story, journey and what you stand for",
                    "Programs / Talks - your sessions, workshops and speaking "
                    "topics, presented clearly",
                    "Gallery - photos and video highlights from your talks "
                    "and events",
                    "Contact - enquiry form, WhatsApp & call buttons, and "
                    "social links",
                ],
            },
            {
                "heading": "Design & build",
                "items": [
                    "Modern, inspiring layout matched to your brand colours "
                    "and photo",
                    "Consistent header and footer with navigation across all "
                    "pages",
                    "Fully responsive - looks right on mobile, tablet and "
                    "desktop",
                    "Fast-loading, optimised images",
                    "Basic on-page setup - page titles, favicon and clean "
                    "URLs",
                    "Social media links (YouTube, Instagram, etc.) in the "
                    "header / footer",
                ],
            },
            {
                "heading": "Contact & delivery",
                "items": [
                    "Contact / enquiry form that delivers to your email",
                    "WhatsApp click-to-chat and click-to-call buttons",
                    "Embedded video / social highlights where useful",
                    "Hosting set up on a free tier and the website taken live",
                    "Help connecting the domain you have arranged",
                    "A walkthrough of the finished website on handover",
                ],
            },
        ],
        "support": REQUIREMENTS,
    },
]

# Payment details (renders a UPI QR on the quotation).
PAYMENT = {
    "account_name": "Prafull Kumar Sharma",
    "upi": "8860640250@idfcfirst",
    "bank": "IDFC First Bank",
    "qr_image": "payment qr.jpeg",
}

# Terms shown on the closing page of the quotation.
TERMS = {
    "validity_days": 15,
    "payment": "50% advance to start, 50% on completion of the work.",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "This is a website-only package of up to {} pages; additional pages are charged separately.".format(MAX_PAGES),
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "Website content, photos and videos are provided by the client.",
        "Timelines begin once the content, photo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
