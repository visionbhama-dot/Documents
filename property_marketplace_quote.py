"""
Bhama Vision - property marketplace platform quotation (plots & flats).

A real-estate marketplace where buyers and sellers deal in plots and flats,
with a public website plus three panels - Seller, Buyer and Super Admin.
Sellers list properties, buyers browse and enquire, and the two parties deal
through enquiries / messaging, while the super admin manages users, listings
and the platform. Hosting is on a free tier; the domain is arranged by the
client (not included). Includes 1 year of bug & error support. Reuses the
Bhama Vision quotation renderer:

    python3 build_property_marketplace_quote.py

Edit price, features, client or terms below, then re-run.
"""

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Prospective Client",
    "company": "Confidential",
    "note": "Property marketplace (plots & flats) - website + Buyer, Seller & Super Admin panels",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Public property marketplace website (plots & flats)",
        "Three panels - Seller, Buyer & Super Admin",
        "Seller panel - list & manage properties, handle enquiries",
        "Buyer panel - search, shortlist, enquire & track deals",
        "Buyer-seller dealing via enquiries / in-platform messaging",
        "Advanced search & filters (type, location, budget, area)",
        "Super Admin - manage users, listings, approvals & reports",
        "Secure login & role-based access for all three roles",
        "Hosting - free tier; SEO-friendly build & SSL",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Online payments / escrow / brokerage collection (add-on)",
        "SMS / OTP, email & map API subscriptions (service by client)",
        "Property content, photos & documents (provided by the client)",
        "Mobile app (Android / iOS) - separate service",
        "Ongoing SEO, ads or AMC (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-098",
        "package": "Property Marketplace + 3 Panels",
        "title": "Property Marketplace (Plots & Flats)",
        "subtitle": "Buyer-seller marketplace for plots & flats with Seller, Buyer & Super Admin panels",
        "price": 32000,
        "price_note": "one-time (design & development)",
        "timeline": "6-9 weeks",
        "summary": (
            "A complete real-estate marketplace platform where buyers and "
            "sellers deal in plots and flats, built as a public website "
            "backed by three panels - Seller, Buyer and Super Admin. Sellers "
            "register and list their plots and flats with photos, price, "
            "location and details, and manage their listings and enquiries "
            "from their own panel. Buyers register, search and filter "
            "properties, shortlist favourites, and connect with sellers "
            "through enquiries and in-platform messaging to take a deal "
            "forward, tracking everything from their panel. The Super Admin "
            "controls the whole platform - approving and moderating "
            "listings, managing buyers and sellers, categories and master "
            "data, and viewing reports. Every role has a secure login with "
            "role-based access. The platform is responsive and SEO-friendly, "
            "secured with SSL, hosted on a free tier, and comes with 1 year "
            "of bug & error support. The domain is arranged by you and we "
            "will help connect it."
        ),
        "sections": [
            {
                "heading": "Public website",
                "items": [
                    "Home with featured plots & flats and a prominent search",
                    "Property listings with advanced search & filters - type "
                    "(plot / flat), location, budget, area / size, status",
                    "Property detail pages - photo gallery, price, location, "
                    "amenities, map & seller enquiry",
                    "Buy / sell landing sections and how-it-works",
                    "About, contact & policy pages",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Seller panel",
                "items": [
                    "Seller registration & profile",
                    "Add, edit & remove property listings (plots & flats)",
                    "Upload photo galleries; set price, location, area & "
                    "status (available / under deal / sold)",
                    "Receive & respond to buyer enquiries and messages",
                    "Mark listings featured (subject to admin rules)",
                    "Dashboard - active listings, views & enquiry counts",
                ],
            },
            {
                "heading": "Buyer panel",
                "items": [
                    "Buyer registration & profile",
                    "Search, filter & shortlist / save properties",
                    "Send enquiries and message sellers to deal",
                    "Track enquiries & deal status in one place",
                    "Saved searches & alerts for matching new listings",
                    "Dashboard - shortlisted properties & conversations",
                ],
            },
            {
                "heading": "Super Admin panel",
                "items": [
                    "Secure admin login with dashboard & key metrics",
                    "Manage buyers & sellers (approve, verify, block)",
                    "Moderate & approve property listings (approval queue)",
                    "Manage categories, locations & master data",
                    "Oversee enquiries / deals and resolve disputes",
                    "Reports & basic analytics (users, listings, enquiries)",
                    "Content / banner management & platform settings",
                ],
            },
            {
                "heading": "Dealing, backend & integrations",
                "items": [
                    "Buyer-seller dealing via enquiries & in-platform "
                    "messaging",
                    "Enquiry / lead capture linked to each property & user",
                    "REST API, database design & secure data handling",
                    "Map / location hooks for location-based search (service "
                    "by client)",
                    "Email / SMS-OTP integration hooks (service by client)",
                    "Notifications on new enquiries & messages",
                ],
            },
            {
                "heading": "SEO, hosting, support & delivery",
                "items": [
                    "SEO-friendly build - titles, meta, clean URLs, sitemap "
                    "& schema",
                    "SSL (HTTPS) configuration & secure logins",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Deployment to a free-tier host; help connecting your "
                    "domain",
                    "Source handover & a guided walkthrough for all panels",
                    "1 year of bug & error support after launch",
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
    "payment": "40% advance to start, 30% at midway, 30% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the design & development work quoted.",
        "The domain is arranged and paid for by the client; hosting is provided on a free tier. As this is a dynamic platform with logins and a database, the free tier must support a server-side application and database; upgrading to paid hosting (for higher traffic or needs) is optional and the client's choice.",
        "This package covers the website and the three panels (buyer, seller, super admin) with enquiry / messaging-based dealing; online payments / escrow / brokerage collection, and a mobile app, are not included and can be quoted separately.",
        "Map / location, SMS / OTP and email services are arranged and paid for by the client; the platform integrates with them.",
        "Property content, photos and documents are provided by the client; the client is responsible for the accuracy and legality of listings and for verifying buyers / sellers as appropriate.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover new features, content changes or redesigns.",
        "Timelines begin once the content, logo, service access and advance payment are received, and depend on timely client feedback.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
