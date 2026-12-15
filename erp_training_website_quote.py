"""
Bhama Vision - ERP / SAP training website + admin panel quotation content.

An informative ERP / SAP self-study training website (in the style of
erpexams.com) that showcases training modules / courses with details and
prices, with an admin panel to manage courses, content and enquiries.
Hosting is on a free plan; the domain is arranged by the client (not
included). Reuses the Bhama Vision quotation renderer:

    python3 build_erp_training_website_quote.py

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
    "company": "ERP / SAP Training",
    "note": "Informative ERP / SAP training website (erpexams.com style) with admin panel",
}

# Clear includes / excludes shown as two columns on the quotation.
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, responsive informative ERP / SAP training website",
        "Course / module catalog with category listing & detail pages",
        "Per-module details, course content outline & price",
        "Pages: Home, About, Courses / Modules, Materials & Contact",
        "Admin panel to manage courses, modules, prices & content",
        "Enquiry form + WhatsApp click-to-chat & live-chat button",
        "Search to find modules / courses quickly",
        "Hosting - free plan",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Online payments / course purchase & payment gateway (add-on)",
        "Student login / LMS, downloads delivery or video hosting (add-on)",
        "Course content, materials, images & copywriting (client provides)",
        "Logo / brand identity design (separate service)",
        "SEO / marketing campaigns (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-086",
        "package": "ERP Training Website + Admin",
        "title": "ERP / SAP Training Website",
        "subtitle": "Informative ERP / SAP training website (erpexams.com style) with course catalog & admin panel (domain not included)",
        "price": 3500,
        "price_note": "one-time (design & development)",
        "timeline": "7-10 working days",
        "summary": (
            "A clean, informative website for your ERP / SAP self-study "
            "training business, in the style of sites like erpexams.com, "
            "built to present your training modules clearly and bring in "
            "enquiries. The site introduces what you offer and organises "
            "your ERP / SAP courses into a browsable catalog - grouped by "
            "module - where each course has its own page setting out the "
            "content outline, what's covered and the price. Visitors can "
            "search for a module, read the details and get in touch quickly "
            "through an enquiry form, a WhatsApp chat button and a live-chat "
            "link. An admin panel lets you add and manage courses, modules, "
            "prices and content yourself without touching code, and view the "
            "enquiries that come in. The site is fully responsive and "
            "SEO-friendly, and hosting is included on a free plan. The "
            "domain is arranged by you (not included), and we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages (frontend)",
                "items": [
                    "Home - introduction, featured modules, how it works & "
                    "clear call-to-action",
                    "About - your training, experience and approach",
                    "Courses / Modules - catalog grouped by ERP / SAP module "
                    "with search",
                    "Course detail pages - content outline, what's covered, "
                    "duration and price per module",
                    "Materials / Tutorials - a section to list resources or "
                    "sample content",
                    "Contact - enquiry form, WhatsApp, live-chat & call "
                    "buttons",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel (backend)",
                "items": [
                    "Secure admin login with dashboard",
                    "Add, edit & remove courses / modules and their detail "
                    "pages",
                    "Set and update prices, content outline and duration per "
                    "module",
                    "Organise modules into categories / groups",
                    "Change images and content across the website",
                    "View enquiry leads received through the site",
                    "Homepage & banner management + SEO meta per page",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Enquiry, SEO, hosting & delivery",
                "items": [
                    "Enquiry form capturing name, phone, module of interest "
                    "and message - delivered to email & WhatsApp",
                    "Floating WhatsApp click-to-chat, live-chat & "
                    "click-to-call buttons on every page",
                    "Basic on-page SEO - titles, meta descriptions, clean "
                    "URLs and image alt text",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Hosting set up on a free plan with SSL + help connecting "
                    "your domain",
                    "A walkthrough of the finished website on handover",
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
    "payment": "50% advance to start, 50% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the design & development work quoted.",
        "The domain is NOT included - it is arranged and paid for by the client directly; hosting is included on a free plan and we will help connect the domain.",
        "This is an informative catalog website with an admin panel; online payments / course purchase, a student login / LMS, downloads delivery and video hosting are available as add-ons and quoted separately.",
        "Course content, materials, images and copywriting are provided by the client and can be managed via the admin panel.",
        "Hosting is provided on a free plan with SSL; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
