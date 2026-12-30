"""
Bhama Vision - Informative website + admin + 1 year hosting quotation (Rs 3,800).

An informative business website with an admin panel and 1 year of hosting.
The domain is arranged and paid for by the client.
Reuses the Bhama Vision quotation renderer:

    python3 build_informative_admin_hosting_3800_quote.py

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
    "name": "Prospective Client",
    "company": "Confidential",
    "note": "Informative website with admin panel & 1 year hosting",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional informative website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About Us, Services, Gallery & Contact",
        "Admin panel to manage content, gallery & enquiries",
        "Hosting - 1 year included, with SSL (https), website taken live",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - titles, favicon & fast-loading images",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Hosting renewal after the first year",
        "Website content, logo & images (provided by the client)",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-106",
        "package": "Informative Website + Admin + Hosting",
        "title": "Informative Website + Admin",
        "subtitle": "Informative {}-page website with admin panel & 1 year hosting (domain not included)".format(MAX_PAGES),
        "price": 3800,
        "price_note": "one-time (website + admin + 1 year hosting)",
        "timeline": "4-6 working days",
        "summary": (
            "A clean, professional informative website "
            "that presents your business with credibility and brings in "
            "enquiries. You get up to " + str(MAX_PAGES) + " pages - a Home "
            "page that introduces your business, an About Us page covering "
            "your company and experience, a Services page setting out what "
            "you offer, a Gallery, and a Contact page with an enquiry form. "
            "Visitors can reach you in one tap through a WhatsApp chat "
            "button, a click-to-call link or the contact form, with a Google "
            "Map on the contact page. An admin panel lets you update content "
            "and images and view enquiries without touching code. This "
            "package includes 1 year of hosting with SSL, and we take the "
            "site live. The domain is arranged by you and we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - introduction to your business with key "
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
                "heading": "Hosting (included for 1 year)",
                "items": [
                    "Hosting for 1 year with the website set up and taken "
                    "live",
                    "SSL certificate (https) for a secure site",
                    "Help connecting your domain (arranged by you) and the "
                    "enquiry form tested end to end",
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
        "Hosting is included for the first year; renewal from the second year is charged at the prevailing rate.",
        "The domain is not on our side - it is arranged and paid for by the client directly; we will help connect it.",
        "Website content, logo and images are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year bug & error support covers fixes for anything that stops working; it does not cover content changes, new features or redesigns.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
