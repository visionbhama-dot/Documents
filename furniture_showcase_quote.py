"""
Bhama Vision - furniture showcase website quotation content.

A clean, responsive showcase website for a furniture business that
presents products across different furniture categories (sofas, beds,
dining, wardrobes, office and more). Design & development only - no admin
panel. Hosting is included (free plan); the domain is arranged by the
client. Comes with 1 year of bug & error support. Reuses the Bhama Vision
quotation renderer:

    python3 build_furniture_showcase_quote.py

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
    "company": "Confidential",
    "note": "Furniture showcase website (multiple categories) - no admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional, responsive furniture showcase website",
        "Products organised across different furniture categories",
        "Category pages - sofas, beds, dining, wardrobes, office & more",
        "Product cards & detail views with photos, description & details",
        "Enquiry form - submissions reach your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Hosting - free plan",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Admin panel to self-manage products (available as an add-on)",
        "Product photos, descriptions & content (provided by the client)",
        "Online store / cart / payments (this is a showcase site)",
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-071",
        "package": "Furniture Showcase Website",
        "title": "Furniture Showcase Website",
        "subtitle": "Showcase your furniture range across multiple categories",
        "price": 2900,
        "price_note": "one-time (design & development)",
        "timeline": "6-9 working days",
        "summary": (
            "A clean, professional website that puts your furniture range "
            "online and shows it off beautifully. Your products are "
            "organised into different categories - sofas, beds, dining sets, "
            "wardrobes, chairs, tables, office furniture and more - so "
            "visitors can browse by what they are looking for, and each "
            "product is presented with photos, a description and details "
            "such as material, dimensions and finish. Alongside the "
            "catalogue you get the standard pages that give your business a "
            "credible presence, and every page makes it easy to get in "
            "touch: an enquiry form that drops into your email, a WhatsApp "
            "chat button and a click-to-call link. The site is fully "
            "responsive and comes with a free hosting plan and 1 year of bug "
            "& error support. This is a showcase website (no admin panel) - "
            "the pages are built with your content. The domain is arranged "
            "by you, and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - hero banner, featured pieces & category "
                    "highlights",
                    "About Us - your story, craftsmanship and why customers "
                    "should choose you",
                    "Products - full range in a clean grid, browsable by "
                    "category",
                    "Category pages - a dedicated page for each furniture "
                    "type",
                    "Product detail - image gallery, description, material, "
                    "dimensions, finish & enquiry button",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Furniture categories & products",
                "items": [
                    "Products grouped into categories - living room (sofas, "
                    "centre tables), bedroom (beds, wardrobes), dining, "
                    "office, chairs & more",
                    "Each product shown with image gallery, name, "
                    "description and details (material, size, finish, "
                    "colour options)",
                    "Category-wise browsing so visitors find the right type "
                    "quickly",
                    "Featured / best-selling pieces highlighted on the home "
                    "page",
                    "Clean, consistent layout that stays tidy as the range "
                    "grows",
                ],
            },
            {
                "heading": "Enquiries, design & delivery",
                "items": [
                    "Enquiry form capturing name, phone, product of interest "
                    "and message, delivered to your email",
                    "WhatsApp click-to-chat button and click-to-call for "
                    "instant enquiries",
                    "Google Map embedded on the contact page",
                    "Modern design matched to your brand colours and logo",
                    "Fast-loading, mobile-first build tested across major "
                    "browsers & devices",
                    "Hosting set up on a free plan, with help connecting your "
                    "domain",
                    "1 year of support for bugs & errors after launch",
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
    "payment": "50% advance to start, 50% on completion of the work (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "This is a showcase website only - there is no admin panel; an admin panel to add and edit products yourself is available as an add-on and is quoted separately.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included and we will help connect the domain.",
        "Product photos, descriptions and company content are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new products/features or redesigns.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
