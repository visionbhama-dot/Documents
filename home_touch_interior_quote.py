"""
Bhama Vision - Home Touch Interior website quotation.

An informative interior-design website with an admin panel and an on-site
cost / amount calculator (estimate interior cost by area, space type and
package). Hosting is on a free tier; the domain is arranged by the client
(not included). Reuses the Bhama Vision quotation renderer:

    python3 build_home_touch_interior_quote.py

Edit price, features, client or terms below, then re-run.
"""

MAX_PAGES = 6

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Home Touch Interior",
    "company": "Home Touch Interior",
    "note": "Interior-design website with admin panel & cost calculator",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional interior-design website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About, Services, Portfolio, Cost Calculator & Contact",
        "Cost / amount calculator - instant interior estimate",
        "Admin panel to manage content, portfolio & calculator rates",
        "Enquiry form + WhatsApp click-to-chat & click-to-call",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - titles, favicon & fast-loading images",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, logo & project photos (provided by the client)",
        "Online payments / booking",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-096",
        "package": "Interior Website + Admin + Calculator",
        "title": "Home Touch Interior - Website",
        "subtitle": "Interior-design website with an admin panel and an on-site cost calculator (domain not included)",
        "price": 2900,
        "price_note": "one-time (design & development)",
        "timeline": "5-7 working days",
        "summary": (
            "A clean, professional website for Home Touch Interior that "
            "showcases your work, builds trust and brings in enquiries, with "
            "an on-site cost calculator that gives visitors an instant "
            "estimate. You get a Home page that introduces your studio, an "
            "About page, a Services page, a Portfolio gallery to show off "
            "completed interiors, a Cost Calculator page, and a Contact page "
            "with an enquiry form. The calculator lets a visitor pick their "
            "space / area and a package (e.g. basic, premium, luxury) and "
            "instantly see an estimated amount, with the enquiry captured "
            "for you to follow up. An admin panel lets you manage content, "
            "add portfolio projects and update the rates the calculator "
            "uses - all without touching code. The design is modern, matched "
            "to your brand, and fully responsive, with WhatsApp and "
            "click-to-call buttons and a Google Map. Hosting is included on "
            "a free tier; the domain is arranged by you and we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - introduction, highlights, featured work & a "
                    "clear call-to-action",
                    "About - your studio, approach and why clients choose you",
                    "Services - interior services you offer with short "
                    "descriptions",
                    "Portfolio - image gallery of completed interiors by "
                    "category / room",
                    "Cost Calculator - instant interior cost estimate",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Cost / amount calculator",
                "items": [
                    "Visitor selects area / size (e.g. sq ft) and space type "
                    "(kitchen, bedroom, full home, etc.)",
                    "Choose a package - e.g. basic / premium / luxury",
                    "Instant estimated amount calculated from your rates",
                    "Clear \u201cestimate only\u201d note so expectations are set",
                    "Capture the visitor's details with the estimate as an "
                    "enquiry / lead",
                    "You set and update all calculator rates from the admin "
                    "panel",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Edit page content and images - no coding needed",
                    "Add, edit & remove portfolio projects and categories",
                    "Manage services and homepage banners",
                    "Set & update calculator rates, packages and space types",
                    "View enquiries / leads (including calculator estimates)",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Design, hosting & delivery",
                "items": [
                    "Modern design matched to your brand colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build",
                    "WhatsApp click-to-chat & click-to-call buttons",
                    "Hosting set up on a free tier and the website taken "
                    "live; help connecting your domain",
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
        "This package covers up to {} pages with an admin panel and a cost calculator; additional pages / features are charged separately.".format(MAX_PAGES),
        "The cost calculator provides an indicative estimate only, based on the rates you configure; it is not a binding quotation to your customers.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "Website content, logo and project photos are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
