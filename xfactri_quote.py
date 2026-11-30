"""
Bhama Vision - xfactri business-growth-partner website quotation content.

A modern, conversion-focused website for xfactri, positioned as a business
growth partner - with service pages, a blog and an admin panel to manage
content and leads. Hosting and domain are both arranged by the client (not
included). Comes with 1 year of bug & error support. Reuses the Bhama Vision
quotation renderer:

    python3 build_xfactri_quote.py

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
    "name": "xfactri",
    "company": "xfactri",
    "note": "Business growth partner website with service pages, blog & admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Modern, conversion-focused business website - fully responsive",
        "Home, About, Services, Service detail pages, Blog & Contact",
        "Dedicated service pages for each offering",
        "Blog section managed from the admin panel",
        "Admin panel - services, blog posts, testimonials & leads",
        "Enquiry form, WhatsApp click-to-chat & click-to-call",
        "Client testimonials & trust / logo strip",
        "SEO-friendly build (titles, meta, clean URLs, sitemap)",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Hosting - arranged and paid by the client (not on our side)",
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, team photos & brand imagery (provided by the "
        "client; stock can be sourced separately)",
        "Copywriting & blog-post writing",
        "Online store / cart / payments",
        "SEO campaigns & paid ads (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-076",
        "package": "Business Growth Website + Admin Panel",
        "title": "xfactri - Business Growth Website",
        "subtitle": "Business growth partner website with service pages, blog & admin panel",
        "price": 4800,
        "price_note": "one-time (design & development; hosting & domain by client)",
        "timeline": "10-16 working days",
        "summary": (
            "A modern, conversion-focused website for xfactri, built to "
            "position the brand as a true business growth partner and to "
            "turn visitors into enquiries. It leads with a clear value "
            "proposition and trust signals, explains what you do through "
            "dedicated service pages, builds credibility with client "
            "testimonials, and shares expertise through a blog that brings "
            "in search traffic. A clean, responsive design carries your "
            "brand across every page. Running it is an admin panel from "
            "which you manage services, blog posts, testimonials and the "
            "enquiries that come in. The site is built SEO-friendly so it "
            "can be found on Google, and comes with 1 year of bug & error "
            "support. Hosting and the domain are arranged by you, and we "
            "will help connect and deploy the website to them."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - value proposition, trust strip, why-us, services "
                    "snapshot, testimonials & call-to-action",
                    "About - your story, approach, team & credentials",
                    "Services - overview of your offerings with a clear "
                    "call-to-action",
                    "Service detail pages - a dedicated page per service "
                    "explaining the offering, benefits & process",
                    "Blog - articles to share expertise and bring in search "
                    "traffic",
                    "Contact - enquiry form, WhatsApp & call buttons, address "
                    "& map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Design & content blocks",
                "items": [
                    "Modern, clean design matched to your brand colours, "
                    "logo & fonts",
                    "Reusable sections - stats / metrics, why-us cards, "
                    "process steps and CTA bands",
                    "Client logo / trust strip and testimonial blocks",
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
                    "Write, edit & publish blog posts",
                    "Manage testimonials and client logos",
                    "View & manage enquiries / leads from the contact form",
                    "Homepage banner & featured-content management",
                    "Manage SEO titles & meta descriptions per page",
                    "A guided walkthrough & handover so your team can run it",
                ],
            },
            {
                "heading": "SEO & delivery",
                "items": [
                    "On-page SEO - titles, meta descriptions, clean URLs, "
                    "headings, image alt text & XML sitemap",
                    "Open Graph / social link previews set up",
                    "WhatsApp click-to-chat button & click-to-call",
                    "Fast-loading build tested across major browsers & "
                    "devices",
                    "Deployment to the hosting & domain you arrange, with our "
                    "help connecting them",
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
        "Hosting and domain are not on our side - both are arranged and paid for by the client directly; we will help connect and deploy the website to them.",
        "Website content, team photos and brand imagery are provided by the client; stock imagery can be sourced separately if required.",
        "Copywriting and blog-post writing are not included and can be quoted separately.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new features or redesigns.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
