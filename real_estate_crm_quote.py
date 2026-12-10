"""
Bhama Vision - real-estate website + admin panel with integrated CRM
quotation content.

A premium, responsive real-estate website with a full backend admin panel
and a built-in CRM, so the team manages unlimited property listings, agents
and - most importantly - every lead in one place: capture, assign, track and
follow up through to closing. Hosting is on a free tier; the domain is
arranged by the client (not included). Comes with 1 year of bug & error
support. Reuses the Bhama Vision quotation renderer:

    python3 build_real_estate_crm_quote.py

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
    "note": "Real-estate website + admin panel with integrated CRM & lead management",
}

# Clear includes / excludes shown as two columns on the quotation.
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Premium responsive real-estate website",
        "Full backend admin panel - unlimited property listings",
        "Integrated CRM - all leads managed in one place",
        "Lead capture from every form, WhatsApp & property enquiry",
        "Assign leads to agents, track status & follow-up reminders",
        "Advanced search & filters (type, location, budget, BHK, status)",
        "Interactive map view & agent profiles",
        "Blog / news section (managed from the admin panel)",
        "Hosting - free tier",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Property content, photos & details (provided by the client)",
        "Online payment / booking or EMI calculator integrations",
        "Agent / customer mobile app",
        "Paid third-party map, SMS / email or external CRM subscriptions",
        "SEO / marketing campaigns (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-080",
        "package": "Real-Estate Website + Admin + CRM",
        "title": "Real-Estate Website + CRM",
        "subtitle": "Property website with full backend admin panel & integrated CRM for lead management",
        "price": 22000,
        "price_note": "one-time (design & development)",
        "timeline": "25-35 working days",
        "summary": (
            "A premium, feature-rich real-estate website with a complete "
            "backend admin panel and a built-in CRM, so your team manages "
            "unlimited property listings, agents and - most importantly - "
            "every lead in one place. Visitors get advanced search and "
            "filters, an interactive map view, detailed property pages and "
            "agent profiles, and can send enquiries from any form, property "
            "page or WhatsApp. Each enquiry flows straight into the CRM, "
            "where you capture, assign it to an agent, track its status "
            "through your pipeline, add notes and set follow-up reminders - "
            "so no lead is lost and the whole team works from a single "
            "dashboard. It comes with a blog / news section, a free-tier "
            "hosting plan and 1 year of bug & error support. The domain is "
            "arranged by you (not included), and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Customer-facing website",
                "items": [
                    "Premium responsive website - home, about, property "
                    "listings, property detail, map view, agents, blog, "
                    "enquiry & contact",
                    "Property listings with photos, price, location, type "
                    "(buy / rent), BHK and key details",
                    "Advanced search & filters by property type, location, "
                    "budget, BHK and status",
                    "Interactive map view with property pins and locations",
                    "Property detail pages with photo gallery, amenities and "
                    "an enquiry button",
                    "Agent profiles - photo, contact and the listings "
                    "assigned to each agent",
                    "Blog / news section to publish updates and attract "
                    "visitors",
                    "WhatsApp integration + enquiry forms on every property",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Backend admin panel",
                "items": [
                    "Secure admin login with roles for your team",
                    "Add, edit and remove unlimited property listings - no "
                    "coding needed",
                    "Upload photo galleries and set price, location, type, "
                    "BHK and status (available / sold / rented)",
                    "Mark listings as featured to highlight them on the "
                    "homepage",
                    "Manage agent profiles and assign listings to agents",
                    "Publish and manage blog / news posts from the panel",
                    "Homepage banner & featured-content management",
                    "A guided walkthrough & handover so your team can run it",
                ],
            },
            {
                "heading": "Integrated CRM - leads in one place",
                "items": [
                    "Every enquiry (website forms, property pages & WhatsApp) "
                    "captured automatically into one CRM",
                    "Central leads dashboard - search, filter & view all "
                    "leads together",
                    "Assign leads to agents and track ownership",
                    "Pipeline status for each lead (new / contacted / "
                    "visit scheduled / negotiation / closed / lost)",
                    "Notes, activity history & follow-up reminders per lead",
                    "Link a lead to the property / enquiry it came from",
                    "Lead source tracking to see what's working",
                    "Simple reports - leads by status, agent & source",
                    "Export leads to CSV / Excel",
                ],
            },
            {
                "heading": "Design, hosting & delivery",
                "items": [
                    "Premium design matched to your brand colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Hosting set up on a free tier; deployment and help "
                    "connecting your domain",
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
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "The integrated CRM covers lead capture, assignment, pipeline status, notes, follow-ups and reporting; integrating a paid external CRM (Salesforce, Zoho, etc.) can be quoted separately.",
        "The backend covers property listings, agents, leads and blog content; online payment / booking and EMI calculators are not included and can be quoted separately.",
        "Map view uses a standard embeddable map; any paid map, SMS / email or external service subscription is arranged and paid for by the client directly.",
        "Property content, photos and details are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new pages/features or redesigns.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
