"""
Bhama Vision - informative astrology website + admin panel quotation content.

A clean, informative astrology website focused on presenting astrology
services as clear service pages (kundli / horoscope, matchmaking, vastu,
gemstone, puja and more), with an admin panel to manage them. Hosting is on
a free plan; the domain is arranged by the client (not included). Includes
1 year of support. Reuses the Bhama Vision quotation renderer:

    python3 build_astrology_informative_quote.py

Edit price, features, client or terms below, then re-run.
"""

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
    "company": "Astrology Services",
    "note": "Informative astrology website with service pages & admin panel",
}

# Clear includes / excludes shown as two columns on the quotation.
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, responsive informative astrology website",
        "Service pages for each astrology service you offer",
        "Pages: Home, About, Services (with detail pages), Gallery & Contact",
        "Admin panel to manage services & content",
        "Enquiry form + WhatsApp click-to-chat & call buttons",
        "Basic on-page SEO & Google Map on the contact page",
        "Hosting - free plan",
        "1 year support for any bugs & errors",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Online payments / consultation booking & payment gateway (add-on)",
        "Content, images & copywriting (provided by the client)",
        "Logo / brand identity design (separate service)",
        "Mobile app & ongoing marketing / SEO campaigns",
        "Paid plugins, tools or APIs",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-085",
        "package": "Astrology Website + Admin",
        "title": "Informative Astrology Website",
        "subtitle": "Informative astrology website with service pages, admin panel, free hosting & 1 year support (domain not included)",
        "price": 3500,
        "price_note": "one-time (design & development)",
        "timeline": "6-9 working days",
        "summary": (
            "A clean, informative website for your astrology practice that "
            "presents your services clearly and brings in enquiries. "
            "Visitors learn about you and your experience, then explore your "
            "services - like kundli / horoscope, matchmaking, vastu, "
            "gemstone and puja guidance - each with its own page explaining "
            "what it covers, so people understand exactly what you offer. "
            "They can get in touch easily through an enquiry form that "
            "reaches your email and WhatsApp, a WhatsApp chat button and a "
            "click-to-call button, with a Google Map on the contact page. An "
            "admin panel lets you add and manage services and content "
            "without touching code. The site is fully responsive and "
            "SEO-friendly, hosting is included on a free plan, and the "
            "package comes with 1 year of support for any bugs and errors. "
            "The domain is arranged by you (not included), and we help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages (frontend)",
                "items": [
                    "Home - hero banner, introduction, services snapshot & "
                    "clear call-to-action",
                    "About - your journey, experience and specialities",
                    "Services - overview of all astrology services with a "
                    "clear call-to-action",
                    "Service detail pages - a dedicated page per service "
                    "(kundli / horoscope, matchmaking, vastu, gemstone, puja "
                    "and more) explaining what it covers",
                    "Gallery - photos, events & certificates",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel (backend)",
                "items": [
                    "Secure admin login with dashboard",
                    "Add, edit & remove services and their detail pages",
                    "Change images and content across the website",
                    "Add & manage gallery images and testimonials",
                    "View enquiry leads received through the site",
                    "Homepage & banner management + SEO meta per page",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Enquiry, SEO, hosting & support",
                "items": [
                    "Enquiry form capturing name, phone, service of interest "
                    "and message - delivered to email & WhatsApp",
                    "Floating WhatsApp click-to-chat + click-to-call button "
                    "on every page",
                    "Basic on-page SEO - titles, meta descriptions, clean "
                    "URLs and image alt text",
                    "Google Map on the contact page",
                    "Hosting set up on a free plan with SSL + help connecting "
                    "your domain",
                    "1 year of support for any bugs & errors after launch",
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
    "payment": "50% advance to start, 50% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the design & development work quoted.",
        "The domain is NOT included - it is arranged and paid for by the client directly; we will help connect it to the website.",
        "Hosting is provided on a free plan with SSL; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Content, images and copywriting are provided by the client and can be managed via the admin panel.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new pages / features or redesigns.",
        "Online payments / consultation booking and a payment gateway are available as an add-on and quoted separately.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
