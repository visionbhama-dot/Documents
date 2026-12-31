"""
Bhama Vision - Shah Cabs informative website + admin quotation.

An informative website with an admin panel for a cabs / commercial-cars
business in Amritsar. Hosting is on a free tier; the domain is arranged by the
client (not included). The client's contact numbers and location are featured
on the site. Reuses the Bhama Vision quotation renderer:

    python3 build_shah_cabs_quote.py

Edit price, features, client or terms below, then re-run.
"""

MAX_PAGES = 5

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Shah Cabs",
    "company": "Shah Cabs (Cabs & Commercial Cars), Amritsar",
    "note": "Informative website with admin panel (contact: 8558070795 / 9855307990)",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional informative website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About Us, Services, Gallery & Contact",
        "Admin panel to manage content, gallery & enquiries",
        "Your contact numbers & location featured on the site",
        "Booking / enquiry form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - titles, favicon & fast-loading images",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, logo & images (provided by the client)",
        "Online booking payments / live fare calculator",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-102",
        "package": "Informative Website + Admin",
        "title": "Shah Cabs - Website",
        "subtitle": "Informative {}-page website with an admin panel (domain not included)".format(MAX_PAGES),
        "price": 2500,
        "price_note": "one-time (design & development)",
        "timeline": "4-6 working days",
        "summary": (
            "A clean, professional informative website for Shah Cabs that "
            "builds trust and brings in bookings, with an admin panel so you "
            "can update it yourself. You get up to " + str(MAX_PAGES) + " "
            "pages - a Home page that introduces your cab and commercial-car "
            "services, an About Us page that establishes credibility, a "
            "Services page setting out your fleet and services, a Gallery to "
            "showcase your cars, and a Contact page with a booking / enquiry "
            "form. Your contact numbers and location are featured across the "
            "site, and customers can reach you in one tap through a WhatsApp "
            "chat button, a click-to-call link or the form, with a Google "
            "Map on the contact page. An admin panel lets you manage "
            "content, update the gallery and view enquiries without touching "
            "code. The design is modern and fully responsive. Hosting is "
            "included on a free tier; the domain is arranged by you and we "
            "will help connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - introduction to your cab & commercial-car "
                    "services with a clear call-to-action",
                    "About Us - your business, experience and why customers "
                    "choose you",
                    "Services - your cab services, commercial cars & fleet, "
                    "presented clearly",
                    "Gallery - a simple image gallery to showcase your cars",
                    "Contact - booking / enquiry form, WhatsApp & call "
                    "buttons, address and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Your contact details (featured on the site)",
                "items": [
                    "Business name - Shah Cabs",
                    "Location - Amritsar",
                    "Contact numbers - 8558070795 and 9855307990",
                    "Shown on the header / footer and the contact page, with "
                    "click-to-call, WhatsApp and a Google Map",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Edit page content and images - no coding needed",
                    "Add & manage gallery images and homepage banners",
                    "Manage services / fleet content",
                    "View booking / enquiry submissions",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Design, hosting & delivery",
                "items": [
                    "Modern, professional layout matched to your brand "
                    "colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build",
                    "Hosting set up on a free tier and the website taken "
                    "live; help connecting your domain",
                    "A walkthrough of the finished website on handover",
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
    "payment": "50% advance to start, 50% on completion of the work.",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "This package covers up to {} pages with an admin panel; additional pages are charged separately.".format(MAX_PAGES),
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "Website content, logo and images are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
