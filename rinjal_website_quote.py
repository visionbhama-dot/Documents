"""
Bhama Vision - Rinjal website design quotation (+ optional monthly marketing).

A professional website design whose home page showcases four key services,
with four service pages - design & development only (no admin panel).
Hosting is included (free tier); the domain is arranged by the client (not
included). Comes with 1 year of bug & error support. Optional monthly
marketing services (SEO, Meta Ads, Social Media Marketing) are listed as
recurring add-ons. Reuses the Bhama Vision quotation renderer:

    python3 build_rinjal_website_quote.py

Edit price, features, client or terms below, then re-run.
"""

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Rinjal",
    "company": "Rinjal",
    "note": "Website design with a home page featuring 4 services (no admin panel)",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Professional website design & development",
        "Home page showcasing your 4 key services",
        "4 individual service pages + About & Contact",
        "Modern layout matched to your brand colours & logo",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Mobile, tablet & desktop responsive",
        "Basic on-page SEO - titles, meta & clean URLs",
        "Hosting - free tier; SSL (HTTPS)",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Admin panel (this is a design & development package)",
        "Website content, logo & images (provided by the client)",
        "Online store / payments",
        "Monthly marketing services - optional & recurring (see below)",
        "Ad spend / budget for campaigns (paid by the client)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-100",
        "package": "Website Design (4 Services)",
        "title": "Rinjal - Website Design",
        "subtitle": "Website with a home page featuring 4 services - design & development (domain not included)",
        "price": 4800,
        "price_note": "one-time website (optional monthly marketing below)",
        "timeline": "5-7 working days",
        "summary": (
            "A clean, professional website for Rinjal, designed to present "
            "your business and convert visitors into enquiries. The home "
            "page is built around your four key services, each with a clear "
            "section and call-to-action, backed by four dedicated service "
            "pages that explain what you offer, plus an About page and a "
            "Contact page with an enquiry form. Visitors can reach you in "
            "one tap through a WhatsApp chat button, a click-to-call link or "
            "the contact form. The design is modern, matched to your brand "
            "colours and logo, and fully responsive across mobile, tablet "
            "and desktop, with basic on-page SEO and SSL. Hosting is "
            "included on a free tier; the domain is arranged by you and we "
            "will help connect it. The package comes with 1 year of bug & "
            "error support. Optional monthly marketing services - SEO, Meta "
            "Ads and Social Media Marketing - are available on a recurring "
            "basis and are listed below."
        ),
        "sections": [
            {
                "heading": "Website pages & design",
                "items": [
                    "Home - hero, your 4 key services as clear sections, "
                    "highlights & a strong call-to-action",
                    "4 service pages - one per service, explaining what you "
                    "offer",
                    "About - your business, strengths and why clients choose "
                    "you",
                    "Contact - enquiry form, WhatsApp & call buttons and map",
                    "Modern design matched to your brand colours & logo",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Technical, hosting & support",
                "items": [
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "SSL (HTTPS) configuration",
                    "Fast-loading, optimised images",
                    "Hosting set up on a free tier; help connecting your "
                    "domain",
                    "A walkthrough of the finished website on handover",
                    "1 year of bug & error support after launch",
                ],
            },
            {
                "heading": "Optional monthly marketing services (recurring)",
                "items": [
                    "SEO service (recurring)  -  \u20b93,500 / month",
                    "Meta Ads - 3 campaigns / month  -  \u20b96,000 / month "
                    "(ad budget on client side, paid to Meta)",
                    "Social Media Marketing - 13 posts + 5 videos / month  -  "
                    "\u20b98,000 / month",
                    "Each service is optional, billed monthly and can be "
                    "started or stopped as you wish",
                ],
            },
        ],
        "support": REQUIREMENTS,
    },
]

PAYMENT = {
    "account_name": "Prafull Kumar Sharma",
    "upi": "8860640250@idfcfirst",
    "bank": "IDFC First Bank",
    "qr_image": "payment qr.jpeg",
}

TERMS = {
    "validity_days": 15,
    "payment": "Website: 50% advance to start, 50% on completion. Monthly services: billed monthly in advance.",
    "notes": [
        "All prices are in Indian Rupees (INR). The website is a one-time charge of \u20b94,800; the marketing services are optional and recurring (monthly).",
        "Monthly marketing prices: SEO \u20b93,500 / month; Meta Ads \u20b96,000 / month for 3 campaigns; Social Media Marketing \u20b98,000 / month for 13 posts + 5 videos.",
        "For Meta Ads, the advertising budget / ad spend is paid directly by the client to Meta and is separate from the \u20b96,000 / month management fee.",
        "This is a design & development package without an admin panel; content updates after handover can be done by us on request or quoted as an admin add-on.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new pages / features or redesigns.",
        "Website content, logo and images are provided by the client; timelines begin once these and the advance are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
