"""
Bhama Vision - Kapital Global informative website quotation.

An informative business website with an admin panel for Kapital Global,
delivered with a domain and hosting included for the first year.
Reuses the Bhama Vision quotation renderer:

    python3 build_kapital_global_quote.py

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
    "name": "Kapital Global",
    "company": "Kapital Global",
    "note": "Informative website with domain & hosting included",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional informative website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About Us, Services, Gallery & Contact",
        "Admin panel to manage content, gallery & enquiries",
        "Domain - 1 year registration (.com or .in) included",
        "Hosting - 1 year included, website set up and taken live",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - titles, favicon & fast-loading images",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain & hosting renewal after the first year",
        "Premium domain names or extensions beyond .com / .in",
        "Website content, logo & images (provided by the client)",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-104",
        "package": "Informative Website + Domain & Hosting",
        "title": "Kapital Global - Website",
        "subtitle": "Informative {}-page website with admin panel, domain & hosting included".format(MAX_PAGES),
        "price": 3000,
        "price_note": "one-time (website + 1 year domain & hosting)",
        "timeline": "4-6 working days",
        "summary": (
            "A clean, professional informative website for Kapital Global "
            "that presents your business with credibility and brings in "
            "enquiries. You get up to " + str(MAX_PAGES) + " pages - a Home "
            "page that introduces Kapital Global, an About Us page covering "
            "your company and experience, a Services page setting out what "
            "you offer, a Gallery, and a Contact page with an enquiry form. "
            "Visitors can reach you in one tap through a WhatsApp chat "
            "button, a click-to-call link or the contact form, with a Google "
            "Map on the contact page. An admin panel lets you update content "
            "and images and view enquiries without touching code. This "
            "package is complete and ready to go live: the domain (.com or "
            ".in) and hosting are included for the first year, and we "
            "register, set up and connect everything for you."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - introduction to Kapital Global with key "
                    "highlights and a clear call-to-action",
                    "About Us - your company, vision and why clients trust "
                    "you",
                    "Services - the services you offer, presented clearly",
                    "Gallery - a simple image gallery for your office, team "
                    "and work",
                    "Contact - enquiry form, WhatsApp & call buttons, "
                    "address and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Edit page content and images - no coding needed",
                    "Add & manage gallery images and homepage banners",
                    "Manage services content",
                    "View enquiries received through the site",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Domain & hosting (included for 1 year)",
                "items": [
                    "Domain registration for 1 year - your choice of .com or "
                    ".in, subject to availability",
                    "Domain registered in the client's name",
                    "Hosting for 1 year with the website set up and taken "
                    "live",
                    "SSL certificate (https) for a secure site",
                    "Domain connected to hosting and the enquiry form "
                    "tested end to end",
                ],
            },
            {
                "heading": "Design, support & delivery",
                "items": [
                    "Modern, professional layout matched to your brand "
                    "colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build",
                    "1 year bug & error support - fixes for anything that "
                    "stops working",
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
    "payment": "50% advance to start, 50% on completion of the work.",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "This package covers up to {} pages with an admin panel; additional pages are charged separately.".format(MAX_PAGES),
        "The domain (.com or .in, subject to availability) and hosting are included for the first year; renewal from the second year is charged at the prevailing rate.",
        "Premium domain names and other extensions are charged at actual cost.",
        "Website content, logo and images are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year bug & error support covers fixes for anything that stops working; it does not cover content changes, new features or redesigns.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
