"""
Bhama Vision - car listings / newly-launched-cars portal quotation content.

A car information portal in the style of carspider.in - browse newly
launched & upcoming cars with images, variants, specifications and prices,
filter and compare, browse by brand, and generate leads for car loan /
insurance enquiries - backed by an admin panel to manage cars, specs,
brands, leads and blog content. Hosting is included (free plan); the
domain is arranged by the client. Comes with 1 year of bug & error
support. Reuses the Bhama Vision quotation renderer:

    python3 build_car_portal_quote.py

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
    "note": "Car listings / newly-launched-cars portal with admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Responsive car portal website + admin panel",
        "Newly launched & upcoming car listings with images & prices",
        "Car detail pages - variants, specifications, features & gallery",
        "Browse & filter by brand, budget, body type & fuel",
        "Car comparison (side-by-side specifications)",
        "Loan / insurance & on-road-price enquiry forms (lead capture)",
        "Car news / blog section managed from the admin panel",
        "Admin panel - cars, variants, specs, brands, leads & blog",
        "SEO-friendly build (titles, meta, clean URLs, sitemap)",
        "Hosting - free plan; 1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Car data, images, specifications & prices (provided by the client)",
        "Live third-party car-data / price API feeds & their subscription",
        "Online payment / booking with instant confirmation",
        "Loan / insurance partner integrations & their API subscriptions",
        "SMS / email / OTP sending service subscription",
        "SEO campaigns & paid ads (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-074",
        "package": "Car Portal + Admin Panel",
        "title": "Car Listings Portal",
        "subtitle": "Newly-launched-cars portal (carspider.in style) with admin panel",
        "price": 6400,
        "price_note": "one-time (design & development)",
        "timeline": "15-20 working days",
        "summary": (
            "A car-information portal in the style of carspider.in that lets "
            "visitors explore newly launched and upcoming cars and reach you "
            "with enquiries. Each car is presented with an image gallery, "
            "its variants, full specifications, key features and price, and "
            "visitors can browse and filter by brand, budget, body type and "
            "fuel, or compare cars side by side. Car-finance interest is "
            "captured through loan, insurance and on-road-price enquiry "
            "forms that reach you as leads, and a car-news / blog section "
            "helps bring in search traffic. Running it all is an admin panel "
            "from which you manage cars, variants, specifications, brands, "
            "enquiries and blog posts yourself. The portal is built "
            "SEO-friendly so it can be found on Google, and comes with a "
            "free hosting plan and 1 year of bug & error support. The domain "
            "is arranged by you, and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Customer-facing portal",
                "items": [
                    "Home page with banners, newly launched & featured cars "
                    "and browse-by-brand tiles",
                    "Car listing with filters - brand, budget, body type "
                    "(SUV / sedan / hatchback), fuel & transmission - plus "
                    "search & sort",
                    "Car detail page - image gallery, variant list, full "
                    "specifications, key features, mileage & price",
                    "Variant-wise specifications and ex-showroom / on-road "
                    "price display",
                    "Compare cars - side-by-side specifications of two or "
                    "more models",
                    "Newly launched & upcoming cars sections",
                    "Loan, insurance & on-road-price enquiry forms (lead "
                    "capture) with WhatsApp & call buttons",
                    "Car news / blog section for updates & reviews",
                    "Content pages: about, services & contact",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with a simple dashboard",
                    "Manage cars - add, edit, remove; set brand, model, "
                    "body type, fuel & status",
                    "Manage variants with their specifications & prices",
                    "Upload car images & brochures; manage brand list & "
                    "logos",
                    "Manage specification fields so each car shows the right "
                    "details",
                    "View & manage enquiries / leads (loan, insurance, "
                    "on-road price) with status",
                    "Write, edit & publish car news / blog posts",
                    "Homepage banner & featured-car management",
                    "Manage SEO titles & meta descriptions",
                    "A guided walkthrough & handover so your team can run it",
                ],
            },
            {
                "heading": "SEO, design & delivery",
                "items": [
                    "On-page SEO - titles, meta descriptions, clean URLs, "
                    "headings, image alt text & XML sitemap",
                    "Fast-loading, mobile-first build",
                    "Brand-matched design using your colours, logo & fonts",
                    "WhatsApp click-to-chat button & click-to-call",
                    "Testing across major browsers & devices before launch",
                    "Hosting on a free plan, with help connecting your "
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
    "payment": "40% advance to start, 30% at midway, 30% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included and we will help connect the domain.",
        "Car data, images, specifications and prices are provided by the client and managed from the admin panel; live third-party car-data / price API feeds and their subscriptions are not included.",
        "Loan / insurance partner integrations and their API subscriptions, and any SMS / email / OTP service, are arranged and paid for by the client.",
        "Enquiries are captured as leads and reach you by email, WhatsApp and the admin panel; instant online booking / payment is not included.",
        "Timelines begin once the content, car data and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new features or redesigns.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
