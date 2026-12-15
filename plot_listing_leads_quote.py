"""
Bhama Vision - plot / land listing + lead management website quotation.

A responsive website to list plots / land for sale with a backend admin
panel to manage listings and a lead-management dashboard to capture, assign
and track every enquiry in one place. Hosting is on a free tier; the domain
is arranged by the client (not included). Reuses the Bhama Vision quotation
renderer:

    python3 build_plot_listing_leads_quote.py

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
    "note": "Plot / land listing website with backend & lead management",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Responsive plot / land listing website",
        "Backend admin panel - add, edit & manage plot listings",
        "Plot details - location, area, price, dimensions & status",
        "Search & filters (location, budget, area, status)",
        "Plot detail pages with photo gallery, map location & enquiry",
        "Lead-management dashboard - capture, assign & track enquiries",
        "Enquiry forms + WhatsApp click-to-chat integration",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Plot content, photos, documents & details (provided by the client)",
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
        "id": "BV-Q-2026-084",
        "package": "Plot Listing + Lead Management",
        "title": "Plot Listing & Lead Management Website",
        "subtitle": "Plot / land listing website with backend admin panel & lead-management dashboard",
        "price": 9000,
        "price_note": "one-time (design & development)",
        "timeline": "15-20 working days",
        "summary": (
            "A responsive website to showcase your plots / land for sale, "
            "backed by an admin panel to manage listings and a "
            "lead-management dashboard so every enquiry is captured and "
            "tracked in one place. Visitors browse available plots with "
            "search and filters by location, budget, area and status, open "
            "detail pages with a photo gallery, dimensions, price and map "
            "location, and send enquiries that are delivered to your "
            "WhatsApp and captured as leads. From the backend you add and "
            "manage unlimited plot listings and work every lead through a "
            "simple pipeline - new, contacted, visit scheduled and closed - "
            "with notes and follow-ups, so nothing slips through. Hosting is "
            "on a free tier. The domain is arranged by you (not included), "
            "and we will help connect it to the website."
        ),
        "sections": [
            {
                "heading": "Customer-facing website",
                "items": [
                    "Responsive website - home, about, plot listings, plot "
                    "detail, enquiry and contact pages",
                    "Plot listings with photos, location, area, price, "
                    "dimensions and status (available / sold / on hold)",
                    "Search & filters by location, budget, area / size and "
                    "status",
                    "Plot detail pages with photo gallery, key details and a "
                    "map location",
                    "Enquiry button / form on every plot and a WhatsApp "
                    "click-to-chat button",
                    "Content pages: about, contact and policy pages",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Backend admin panel",
                "items": [
                    "Secure admin login with a simple dashboard",
                    "Add, edit and remove unlimited plot listings - no coding "
                    "needed",
                    "Upload photo galleries and set location, area, price, "
                    "dimensions and status",
                    "Mark plots as featured to highlight them on the homepage",
                    "Homepage banner & featured-content management",
                    "A guided walkthrough & handover so your team can run it",
                ],
            },
            {
                "heading": "Lead management",
                "items": [
                    "Every enquiry (website forms, plot pages & WhatsApp) "
                    "captured into one leads dashboard",
                    "Central view - search, filter & see all leads together",
                    "Assign leads to team members and track ownership",
                    "Pipeline status per lead (new / contacted / visit "
                    "scheduled / closed / lost)",
                    "Notes & follow-up reminders per lead",
                    "Link a lead to the plot / enquiry it came from",
                    "Export leads to CSV / Excel",
                ],
            },
            {
                "heading": "Design, hosting & delivery",
                "items": [
                    "Clean design matched to your brand colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Hosting set up on a free tier; deployment and help "
                    "connecting your domain",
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
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "The backend covers plot listings and lead management (capture, assignment, status, notes, follow-ups & export); online payment / booking and EMI calculators are not included and can be quoted separately.",
        "Map location uses a standard embeddable map; any paid map, SMS / email or external CRM subscription is arranged and paid for by the client directly.",
        "Plot content, photos, documents and details are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
