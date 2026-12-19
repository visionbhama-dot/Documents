"""
Bhama Vision - Prithvi Capital Services informative website quotation.

A clean, professional informative website (design & development only) for a
financial / capital services firm. Includes SSL and free-tier hosting; the
domain is arranged by the client (not included). Payment is 40% advance and
the balance after the first website preview. Reuses the Bhama Vision
quotation renderer:

    python3 build_prithvi_capital_quote.py

Edit price, features, client or terms below, then re-run.
"""

MAX_PAGES = 5

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Prithvi Capital Services",
    "company": "Prithvi Capital Services",
    "note": "Informative website (up to {} pages) - design & development".format(MAX_PAGES),
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional informative website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About Us, Services, Why Choose Us & Contact",
        "Modern layout matched to your brand colours & logo",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - page titles, favicon & fast-loading images",
        "SSL certificate (HTTPS) configured",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, logo & images (provided by the client)",
        "Online payments / client login / calculators",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-090",
        "package": "Informative Website",
        "title": "Prithvi Capital Services - Website",
        "subtitle": "Basic {}-page informative website - design & development (with SSL & free-tier hosting)".format(MAX_PAGES),
        "price": 2500,
        "price_note": "one-time (design & development)",
        "timeline": "3-4 working days",
        "summary": (
            "A clean, professional informative website that gets Prithvi "
            "Capital Services online quickly and builds trust with "
            "prospective clients. You get up to " + str(MAX_PAGES) + " pages "
            "- a Home page that introduces your firm, an About Us page that "
            "establishes credibility, a Services page setting out what you "
            "offer, a Why Choose Us page that highlights your strengths, and "
            "a Contact page with an enquiry form. Visitors can reach you in "
            "one tap through a WhatsApp chat button, a click-to-call link or "
            "the contact form, which delivers straight to your email, with a "
            "Google Map on the contact page. The design is modern, matched "
            "to your brand colours and logo, and fully responsive on mobile, "
            "tablet and desktop. The website is secured with an SSL "
            "certificate (HTTPS) and hosting is included on a free tier; the "
            "domain is arranged by you and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Pages we will design & develop",
                "items": [
                    "Home - introduction to your firm with key highlights "
                    "and a clear call-to-action",
                    "About Us - your firm's background, values and why "
                    "clients trust you",
                    "Services - the financial services you offer, presented "
                    "clearly with short descriptions",
                    "Why Choose Us - your strengths, experience and client "
                    "assurances",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "and Google Map",
                ],
            },
            {
                "heading": "Design & build",
                "items": [
                    "Modern, professional layout matched to your brand "
                    "colours and logo",
                    "Consistent header and footer with navigation across all "
                    "pages",
                    "Fully responsive - looks right on mobile, tablet and "
                    "desktop",
                    "Fast-loading, optimised images",
                    "Basic on-page setup - page titles, favicon and clean "
                    "URLs",
                    "Social media links in the header / footer",
                ],
            },
            {
                "heading": "Security, hosting & delivery",
                "items": [
                    "SSL certificate (HTTPS) configured for a secure site",
                    "Contact / enquiry form that delivers to your email",
                    "WhatsApp click-to-chat and click-to-call buttons",
                    "Google Map embedded on the contact page",
                    "Hosting set up on a free tier and the website taken live",
                    "Help connecting the domain you have arranged",
                    "A walkthrough of the finished website on handover",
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
    "payment": "40% advance to start; balance 60% after the first look (first website preview).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "Payment: 40% advance to start the work; the remaining 60% is payable after the first look (first website preview) is shared, before final delivery / go-live.",
        "This is a website-only package of up to {} pages; additional pages are charged separately.".format(MAX_PAGES),
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "An SSL certificate (HTTPS) is configured; where a free SSL is used it is renewed automatically on the hosting / CDN.",
        "Website content, logo and images are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
