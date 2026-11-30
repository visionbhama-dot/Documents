"""
Bhama Vision - GST services website quotation content.

A modern GST / tax-services website in the style of amazonappea.in - a
compliance-services site that presents GST registration, return filing and
related services as clear service pages with document checklists and
enquiry capture, backed by an admin panel to manage services, plans, blog
and leads. Hosting is included (free plan); the domain is arranged by the
client. Comes with 1 year of bug & error support. Reuses the Bhama Vision
quotation renderer:

    python3 build_gst_services_quote.py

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
    "note": "GST services website (amazonappea.in style) with admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Modern GST / tax-services website - fully responsive",
        "Home, About, Services, Service detail pages, Blog & Contact",
        "Dedicated service pages (GST registration, return filing, etc.)",
        "Per-service document checklist, pricing & 'apply now' enquiry",
        "Blog / updates section managed from the admin panel",
        "Admin panel - services, plans, blog, testimonials & leads",
        "Enquiry form, WhatsApp click-to-chat & click-to-call",
        "SEO-friendly build (titles, meta, clean URLs, sitemap)",
        "Hosting - free plan; 1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, logos & brand imagery (provided by the client; "
        "stock can be sourced separately)",
        "Copywriting & blog-post writing",
        "Online payment gateway / client-login filing portal",
        "GST filing software / government API integration",
        "SEO campaigns & paid ads (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-077",
        "package": "GST Services Website + Admin Panel",
        "title": "GST Services Website",
        "subtitle": "GST / tax-services website (amazonappea.in style) with admin panel",
        "price": 8000,
        "price_note": "one-time (design & development; free hosting)",
        "timeline": "12-18 working days",
        "summary": (
            "A modern, trust-building GST services website in the style of "
            "sites like amazonappea.in - built to present your compliance "
            "services clearly and turn visitors into enquiries. The site "
            "leads with a strong value proposition and trust signals, then "
            "lays out your offerings - GST registration, GST return filing, "
            "amendments, cancellation, notices and related tax services - as "
            "dedicated service pages, each with what's covered, the document "
            "checklist, pricing and an 'apply now' enquiry button. "
            "Testimonials and a stats / trust strip build credibility, and a "
            "blog / updates section keeps clients informed and brings in "
            "search traffic. Running it is an admin panel from which you "
            "manage services, service plans, blog posts, testimonials and "
            "the enquiries that come in. The site is built SEO-friendly so "
            "it can be found on Google, and comes with a free hosting plan "
            "and 1 year of bug & error support. The domain is arranged by "
            "you, and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - value proposition, trust strip, services "
                    "snapshot, why-us, testimonials & call-to-action",
                    "About - your story, team, credentials & approach",
                    "Services - overview of all GST / tax services with clear "
                    "calls-to-action",
                    "Service detail pages - a dedicated page per service with "
                    "what's covered, document checklist, pricing & 'apply "
                    "now'",
                    "Blog / Updates - articles & GST news to inform clients "
                    "and bring in search traffic",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "& map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Design & content blocks",
                "items": [
                    "Modern, clean, trust-focused design matched to your "
                    "brand colours, logo & fonts",
                    "Reusable sections - stats / metrics, why-us cards, "
                    "process steps and CTA bands",
                    "Service cards with pricing and document checklists",
                    "Client testimonial blocks and trust / logo strip",
                    "Fixed top navigation with a clear primary call-to-action",
                    "Fast-loading, mobile-first build",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with a simple dashboard",
                    "Manage services & service pages - add, edit, reorder & "
                    "remove",
                    "Manage service plans - pricing, inclusions & document "
                    "checklists",
                    "Write, edit & publish blog / update posts",
                    "Manage testimonials and client logos",
                    "View & manage enquiries / leads from the contact & "
                    "'apply now' forms",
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
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free plan and we will help connect the domain.",
        "Website content, service descriptions, logos and brand imagery are provided by the client; stock imagery can be sourced separately if required.",
        "Copywriting and blog-post writing are not included and can be quoted separately.",
        "This package is a marketing / services website with an admin panel; it does not include a client-login filing portal, payment gateway or GST filing software / government API integration (can be quoted separately).",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new features or redesigns.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
