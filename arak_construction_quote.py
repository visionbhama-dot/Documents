"""
Bhama Vision - Arak Construction Pvt. Ltd. informative website + SEO quotation.

A clean, informative website for a construction company, with on-page SEO,
Google Search Console indexing and a Google My Business profile. Hosting is
on a free plan; the domain is arranged and paid by the client (not included).
Includes 1 year of support. Reuses the Bhama Vision quotation renderer:

    python3 build_arak_construction_quote.py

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
    "name": "Arak Construction Pvt. Ltd.",
    "company": "Arak Construction Pvt. Ltd.",
    "note": "Informative website (up to {} pages) with SEO".format(MAX_PAGES),
}

# Clear includes / excludes shown as two columns on the quotation.
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional informative website (up to {} pages)".format(
            MAX_PAGES),
        "Pages: Home, About Us, Services, Projects/Gallery & Contact",
        "Modern layout matched to your brand colours & logo",
        "On-page SEO setup - titles, meta tags, headings & sitemap",
        "Google Search Console setup & indexing",
        "Google My Business profile setup (local search & Maps)",
        "Contact / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Hosting - free plan",
        "1 year support (bug fixes / things that stop working)",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not included on our side)",
        "Website content, logo & images (provided by the client)",
        "Backend / admin panel (this is a website-only package)",
        "Online store / cart / payments",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "Ongoing monthly SEO or ad campaigns (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-075",
        "package": "Informative Website + SEO",
        "title": "Informative Website + SEO",
        "subtitle": "Informative {}-page website with SEO, Search Console indexing & Google My Business".format(
            MAX_PAGES),
        "price": 4800,
        "price_note": "one-time (free hosting; domain arranged by client)",
        "timeline": "7-12 working days",
        "summary": (
            "A clean, professional informative website for Arak Construction "
            "Pvt. Ltd. with search visibility built in. You get up to "
            + str(MAX_PAGES) + " pages - a Home page that introduces your "
            "construction business, an About Us page that builds trust, a "
            "Services page setting out what you offer, a Projects / Gallery "
            "page to showcase completed work, and a Contact page with an "
            "enquiry form. We set up on-page SEO, get the site indexed on "
            "Google via Search Console, and create your Google My Business "
            "profile so you show up in local searches and on Maps. Visitors "
            "can reach you in one tap through a WhatsApp chat button, a "
            "click-to-call link or the contact form, which delivers straight "
            "to your email. The design is modern, matched to your brand "
            "colours and logo, and fully responsive on mobile, tablet and "
            "desktop. Hosting is on a free plan; the domain is arranged by "
            "you and we will help connect it. The package includes 1 year of "
            "support."
        ),
        "sections": [
            {
                "heading": "Pages we will design & develop",
                "items": [
                    "Home - introduction to your construction business with "
                    "key highlights and a clear call-to-action",
                    "About Us - your story, strengths and why clients should "
                    "choose you",
                    "Services - what you offer (civil work, contracting, "
                    "projects) presented clearly with short descriptions",
                    "Projects / Gallery - an image gallery to showcase "
                    "completed and ongoing work",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "and Google Map",
                ],
            },
            {
                "heading": "SEO & search visibility",
                "items": [
                    "On-page SEO setup - page titles, meta tags, headings, "
                    "sitemap & basic speed optimization",
                    "Google Search Console setup and indexing so your site "
                    "appears on Google",
                    "Google My Business profile setup for local search & Maps",
                    "Clean, SEO-friendly URLs and fast-loading images",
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
                    "Favicon and social media links in the header / footer",
                ],
            },
            {
                "heading": "Contact & delivery",
                "items": [
                    "Contact / enquiry form that delivers to your email",
                    "WhatsApp click-to-chat and click-to-call buttons",
                    "Google Map embedded on the contact page",
                    "Hosting set up on a free plan and the website taken live",
                    "Help connecting the domain you have arranged",
                    "A walkthrough of the finished website on handover",
                    "1 year of support after launch",
                ],
            },
            {
                "heading": "Pricing breakdown",
                "items": [
                    "Informative website (up to {} pages) + on-page SEO + "
                    "Search Console indexing + Google My Business  -  "
                    "\u20b94,800".format(MAX_PAGES),
                    "Hosting  -  Free plan (\u20b90)",
                    "Domain  -  Arranged & paid by client (not included)",
                    "1 year support  -  Included",
                    "Total  -  \u20b94,800 (one-time)",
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
        "This is a website-only package of up to {} pages; additional pages are charged separately.".format(
            MAX_PAGES),
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free plan and we will help connect the domain.",
        "1 year support covers bug fixes and anything that stops working (non-functional issues). It does not cover content changes, new features or redesigns.",
        "Website content, logo and images are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "SEO here is a one-time on-page setup + indexing; ongoing monthly SEO is a separate service.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
