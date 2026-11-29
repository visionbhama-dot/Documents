"""
Bhama Vision - corporate / agency website quotation content.

A premium, modern corporate website in the style of hatchworks.com - a
professional services / technology company marketing site with a strong
value proposition, methodology / process section, services, case studies,
testimonials, insights / blog and contact, backed by an admin panel to
manage content and leads. Hosting is included (free plan); the domain is
arranged by the client. Comes with 1 year of bug & error support. Reuses
the Bhama Vision quotation renderer:

    python3 build_agency_website_quote.py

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
    "note": "Corporate / agency website (hatchworks.com style) with admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Premium, modern corporate / agency website - fully responsive",
        "Home, About, Services, Process, Case Studies, Insights & Contact",
        "Services & methodology / process sections to explain how you work",
        "Case-study / portfolio showcase with detail pages",
        "Client testimonials & logo / trust strip",
        "Insights / blog section managed from the admin panel",
        "Admin panel - services, case studies, blog, testimonials & leads",
        "Enquiry form, WhatsApp click-to-chat & click-to-call",
        "SEO-friendly build (titles, meta, clean URLs, sitemap)",
        "Hosting - free plan; 1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, team photos & brand imagery (provided by the "
        "client; stock can be sourced separately)",
        "Copywriting, case-study writing & custom illustration",
        "Online store / cart / payments",
        "Multi-language versions of the website",
        "SEO campaigns & paid ads (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-072",
        "package": "Corporate Website + Admin Panel",
        "title": "Corporate / Agency Website",
        "subtitle": "Premium corporate website (hatchworks.com style) with admin panel",
        "price": 5800,
        "price_note": "one-time (design & development)",
        "timeline": "12-18 working days",
        "summary": (
            "A premium, modern corporate website in the style of sites like "
            "hatchworks.com - built to position your company as a credible, "
            "outcome-driven partner and to turn visitors into enquiries. It "
            "leads with a strong value proposition and trust signals, "
            "explains what you do and how you work through clear services "
            "and a methodology / process section, proves it with case "
            "studies and client testimonials, and shares your expertise "
            "through an insights / blog section. A clean, spacious, "
            "responsive design carries your brand across every page. Running "
            "it is an admin panel from which you manage services, case "
            "studies, blog posts, testimonials and the enquiries that come "
            "in. The site is built SEO-friendly so it can be found on "
            "Google, and comes with a free hosting plan and 1 year of bug & "
            "error support. The domain is arranged by you, and we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - strong value proposition, trust strip, why-us, "
                    "services snapshot, featured work, testimonials & "
                    "call-to-action",
                    "About - company story, approach, team & credentials",
                    "Services - your offerings explained clearly, each with "
                    "its own detail section",
                    "Process / Methodology - how you work, shown as clear, "
                    "numbered steps",
                    "Case Studies / Our Work - listing with detail pages "
                    "(challenge, approach, results)",
                    "Insights / Blog - articles to share expertise and bring "
                    "in search traffic",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "& map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Design & content blocks",
                "items": [
                    "Premium, spacious, modern corporate design matched to "
                    "your brand colours, logo & fonts",
                    "Reusable sections - stats / metrics, why-us cards, "
                    "process steps and CTA bands",
                    "Client logo / trust strip and testimonial blocks",
                    "Case-study cards with outcome highlights",
                    "Fixed top navigation with a clear primary call-to-action",
                    "Fast-loading, mobile-first build",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with a simple dashboard",
                    "Manage services - add, edit, reorder & remove",
                    "Manage case studies / portfolio with images & results",
                    "Write, edit & publish insights / blog posts",
                    "Manage testimonials and client logos",
                    "View & manage enquiries / leads from the contact form",
                    "Homepage banner & featured-content management",
                    "Manage SEO titles & meta descriptions per page",
                    "A guided walkthrough & handover so your team can run it",
                ],
            },
            {
                "heading": "SEO, hosting & delivery",
                "items": [
                    "On-page SEO - titles, meta descriptions, clean URLs, "
                    "headings, image alt text & XML sitemap",
                    "Open Graph / social link previews set up",
                    "WhatsApp click-to-chat button & click-to-call",
                    "Fast-loading build tested across major browsers & "
                    "devices",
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
    "payment": "40% advance to start, 30% at midway, 30% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included and we will help connect the domain.",
        "Website content, case-study text, team photos and brand imagery are provided by the client; stock imagery can be sourced separately if required.",
        "Copywriting, case-study writing and custom illustration are not included and can be quoted separately.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new features or redesigns.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
