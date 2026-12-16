"""
Bhama Vision - online training & certification website + admin panel quote.

An informative online training website that presents courses / programs and
issues certificates, with an admin panel to manage courses, enrolments and
certificates. Hosting is on a free tier; the domain is arranged by the client
(not included). Reuses the Bhama Vision quotation renderer:

    python3 build_training_certification_quote.py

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
    "note": "Online training & certification website with admin panel",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Responsive online training & certification website",
        "Course / program catalog with category listing & detail pages",
        "Per-course details - outline, duration, fee & enrol / enquire",
        "Certificate section - issue certificates & online verification",
        "Pages: Home, About, Courses, Certification, Contact",
        "Admin panel - courses, enrolments & certificates",
        "Enquiry / enrolment form + WhatsApp click-to-chat & call",
        "Hosting - free tier",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Online payments / payment gateway (add-on)",
        "Full LMS - video hosting, online exams / quizzes & student login "
        "portal (add-on)",
        "Course content, materials, images & copywriting (client provides)",
        "Logo / brand identity design (separate service)",
        "SEO / marketing campaigns (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-088",
        "package": "Training & Certification Website + Admin",
        "title": "Online Training & Certification Website",
        "subtitle": "Training & certification website with course catalog, certificate issuance & admin panel (domain not included)",
        "price": 3900,
        "price_note": "one-time (design & development)",
        "timeline": "8-12 working days",
        "summary": (
            "A clean, responsive website for your online training and "
            "certification business, built to present your courses clearly, "
            "bring in enrolments and issue certificates. The site introduces "
            "what you offer and organises your training programs into a "
            "browsable catalog where each course has its own page setting "
            "out the outline, duration, fee and an enrol / enquire button. A "
            "dedicated certification section lets you issue certificates to "
            "learners and gives visitors an online certificate-verification "
            "lookup to confirm authenticity. An admin panel lets you add and "
            "manage courses, track enrolments and manage certificates "
            "yourself without touching code, and view the enquiries that "
            "come in. The site is fully responsive and SEO-friendly, and "
            "hosting is included on a free tier. The domain is arranged by "
            "you (not included), and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Website pages (frontend)",
                "items": [
                    "Home - introduction, featured courses, how it works & "
                    "clear call-to-action",
                    "About - your training, trainers, experience & approach",
                    "Courses / Programs - catalog grouped by category with "
                    "search",
                    "Course detail pages - outline, duration, fee and an "
                    "enrol / enquire button",
                    "Certification - about your certificates + online "
                    "certificate-verification lookup",
                    "Contact - enquiry / enrolment form, WhatsApp & call "
                    "buttons",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Certification features",
                "items": [
                    "Issue certificates to learners from the admin panel",
                    "Unique certificate ID / number per certificate",
                    "Public certificate-verification page (enter ID to "
                    "verify)",
                    "Downloadable / printable certificate template matched "
                    "to your brand",
                    "Certificate records maintained in the admin panel",
                ],
            },
            {
                "heading": "Admin panel (backend)",
                "items": [
                    "Secure admin login with dashboard",
                    "Add, edit & remove courses / programs and detail pages",
                    "Set and update fees, outline and duration per course",
                    "Organise courses into categories / groups",
                    "Manage enrolments / enquiries received through the site",
                    "Issue, manage & revoke certificates",
                    "Homepage & banner management + SEO meta per page",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "SEO, hosting & delivery",
                "items": [
                    "Basic on-page SEO - titles, meta descriptions, clean "
                    "URLs & image alt text",
                    "WhatsApp click-to-chat & click-to-call buttons",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Hosting set up on a free tier with SSL + help "
                    "connecting your domain",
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
    "payment": "50% advance to start, 50% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the design & development work quoted.",
        "The domain is NOT included - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "This package is an informative training & certification website with an admin panel and certificate issuance / verification; a full LMS (video hosting, online exams / quizzes, student login portal) and online payments are available as add-ons and quoted separately.",
        "Course content, materials, certificate text, images and copywriting are provided by the client and can be managed via the admin panel.",
        "Hosting is provided on a free tier with SSL; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
