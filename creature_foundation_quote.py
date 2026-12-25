"""
Bhama Vision - Creature Foundation website + admin panel quotation.

An informative website for a foundation / NGO with an admin panel to manage
content, programs, gallery and news. Hosting is on a free tier; the domain is
arranged by the client (not included). Payment is Rs 500 advance and Rs 2,700
on completion (scheduled 5 December). Reuses the Bhama Vision quotation
renderer:

    python3 build_creature_foundation_quote.py

Edit price, features, client or terms below, then re-run.
"""

MAX_PAGES = 6

COMPANY = {
    "name": "Bhama Vision",
    "tagline": "Websites, apps & AI for growing businesses",
    "email": "info@bhamavision.com",
    "phone": "+91 88606 40250",
    "website": "www.bhamavision.com",
    "location": "India",
}

CLIENT = {
    "name": "Creature Foundation",
    "company": "Creature Foundation",
    "note": "Foundation / NGO website with admin panel",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Clean, professional foundation website (up to {} pages)".format(MAX_PAGES),
        "Pages: Home, About, Programs / Causes, Gallery, Get Involved & "
        "Contact",
        "Admin panel to manage content, programs, gallery & news",
        "Donation details / Get-Involved section (info display)",
        "Enquiry / volunteer form that delivers to your email",
        "WhatsApp click-to-chat & click-to-call buttons",
        "Google Map on the contact page",
        "Mobile, tablet & desktop responsive",
        "Basic on-page setup - titles, favicon & fast-loading images",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Website content, logo & images (provided by the client)",
        "Online donation payment gateway (add-on, if required)",
        "Pages beyond {} (charged per additional page)".format(MAX_PAGES),
        "SEO campaigns, ads or social media marketing (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-099",
        "package": "Foundation Website + Admin",
        "title": "Creature Foundation - Website",
        "subtitle": "Foundation / NGO website with an admin panel (domain not included)",
        "price": 3200,
        "price_note": "one-time (design & development)",
        "timeline": "Scheduled completion by 5 December",
        "summary": (
            "A clean, warm and professional website for Creature Foundation "
            "that tells your story, showcases your work and makes it easy "
            "for people to get involved. You get a Home page that "
            "introduces your mission, an About page that builds trust, a "
            "Programs / Causes page setting out the work you do, a Gallery "
            "to show your activities and impact, a Get Involved page with "
            "donation and volunteering details, and a Contact page with an "
            "enquiry form. An admin panel lets you manage content, add "
            "programs, update the gallery and publish news yourself without "
            "touching code. Visitors can reach you in one tap through a "
            "WhatsApp chat button, a click-to-call link or the contact / "
            "volunteer form, with a Google Map on the contact page. The "
            "design is modern and fully responsive, hosting is included on "
            "a free tier, and the domain is arranged by you - we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Website pages",
                "items": [
                    "Home - mission introduction, highlights, impact & a "
                    "clear call-to-action",
                    "About - your story, vision, team & values",
                    "Programs / Causes - the work and initiatives you run",
                    "Gallery - photos of your activities, events & impact",
                    "Get Involved - donation details and volunteer "
                    "information",
                    "Contact - enquiry / volunteer form, WhatsApp & call "
                    "buttons, address and Google Map",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Edit page content and images - no coding needed",
                    "Add, edit & remove programs / causes",
                    "Manage gallery images and homepage banners",
                    "Publish & manage news / updates",
                    "View enquiries / volunteer submissions",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "Design, hosting & delivery",
                "items": [
                    "Modern, warm design matched to your brand colours and "
                    "logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first build",
                    "WhatsApp click-to-chat & click-to-call buttons; Google "
                    "Map on contact",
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
    "payment": "\u20b9500 advance to start; balance \u20b92,700 on completion of the website (due 5 December, the scheduled completion date). Total \u20b93,200.",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted. Total price is \u20b93,200.",
        "Payment: \u20b9500 advance to start the work, and the balance of \u20b92,700 on completion of the website - scheduled for 5 December (payable on the completion / delivery date).",
        "This package covers up to {} pages with an admin panel; additional pages are charged separately.".format(MAX_PAGES),
        "The donation / Get-Involved section displays your donation details; an online donation payment gateway is not included and can be added as an add-on if required.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "Website content, logo and images are provided by the client; the 5 December completion date assumes content, logo and the advance are received in time and feedback is timely.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
