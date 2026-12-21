"""
Bhama Vision - Aryai multi-project platform website quotation.

A multi-project "umbrella" platform website for Aryai that showcases student
projects, theories and AI models/links, with a public library anyone can
access and use, an AI Search / Tutor mode, bilingual (English + Hindi)
content, an innovations blog with moderated community submissions and social-
media share automation, and an admin panel to manage and add content later.
All accounts (database, hosting & services) are registered under the client's
email, source files are handed over via GitHub, and 1 year of bug & error
support is included. Reuses the Bhama Vision quotation renderer:

    python3 build_aryai_platform_quote.py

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
    "name": "Aryai",
    "company": "Aryai",
    "note": "Multi-project platform website (projects, model library, AI tutor, blog) with admin panel",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Umbrella multi-project platform website (future-ready)",
        "Pages: Home/Overview, Projects/Theory, Collaborate, About, "
        "Privacy, Takedown/Credit Notice",
        "Project & model showcase - upload links & models with credits",
        "Public Library - anyone can access & use the models/links",
        "AI Search / Tutor mode via a secure backend proxy",
        "Bilingual English + Hindi (EN | HI) with /en/ & /hi/ routing",
        "Innovations Blog (CMS) + moderated 'Submit Idea' queue",
        "Social share - OG tags, FB/Instagram & Snapchat 9:16 export",
        "Admin panel to manage & add content later",
        "SEO-friendly build & SSL; GitHub source handover",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain, hosting & database - registered under the client's email "
        "(client-owned); any paid plans billed to the client",
        "AI API usage / billing (Google AI Studio / API key) - client's, "
        "protected by a backend proxy + spending cap",
        "Content, diagrams, models, translations' source text & images "
        "(provided by the client)",
        "New features / pages / redesigns beyond this scope",
        "Paid plugins, themes or third-party service subscriptions",
        "Annual Maintenance Contract (AMC) - optional, from year 2 (see "
        "terms)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-092",
        "package": "Aryai Platform + Admin Panel",
        "title": "Aryai - Multi-Project Platform Website",
        "subtitle": "Projects & model-library platform with AI tutor, bilingual content, blog & admin panel",
        "price": 6500,
        "price_note": "one-time (design & development)",
        "timeline": "15-22 working days",
        "summary": (
            "A multi-project \u201cumbrella\u201d platform website for Aryai that "
            "showcases projects, theories and the AI models and links you "
            "create, and gives visitors a public library where anyone can "
            "access and use them. The main site is built as a platform so "
            "future projects can be added easily (e.g. under /projects/... "
            "or a subdomain). It includes clear project pages with student "
            "credits and citation / reference notes, an AI Search / Tutor "
            "mode wired to your AI logic through a secure backend proxy (the "
            "API key is never exposed in the frontend) with a hard spending "
            "cap / rate limit, and full bilingual support in English and "
            "Hindi with an EN | HI toggle and /en/ and /hi/ routing. An "
            "innovations blog (CMS) lets you publish articles and "
            "experiments, visitors can submit ideas through a moderated "
            "\u201cSubmit Idea\u201d queue (nothing goes live without approval), and "
            "each post is ready to share with Open Graph tags, Facebook / "
            "Instagram automation and a Snapchat-ready 9:16 export. An admin "
            "panel lets you manage everything and add new content and models "
            "later. All accounts (domain, hosting and database) are "
            "registered under your email so ownership stays with you, the "
            "source is handed over via GitHub, and the package includes 1 "
            "year of bug & error support."
        ),
        "sections": [
            {
                "heading": "Brand structure & pages",
                "items": [
                    "Umbrella brand structure - main site as a multi-project "
                    "platform, ready for future projects (e.g. "
                    "/projects/aryace or a subdomain)",
                    "Home / Overview - with student project credit and clear "
                    "citation / reference notes",
                    "Projects / Theory pages - visual diagrams, formulas and "
                    "safe interactive sliders",
                    "Collaborate / Join a Project page",
                    "About, Privacy Policy and Takedown / Credit Notice "
                    "pages",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Project & model showcase + public library",
                "items": [
                    "Showcase projects and models you create, each with a "
                    "link, description and credits",
                    "Upload / add links and model files from the admin panel",
                    "Public Library section - browse, search and filter all "
                    "models & links",
                    "Anyone can access and use the library items (open "
                    "access)",
                    "Categories / tags so the library stays organised as it "
                    "grows",
                ],
            },
            {
                "heading": "AI Search / Tutor mode",
                "items": [
                    "Clean web interface (or subdomain) for your AI tutor "
                    "logic (e.g. a Google AI Studio prototype)",
                    "API key kept strictly server-side via a backend proxy - "
                    "never exposed in the frontend",
                    "Hard monthly spending cap and rate limit enforced to "
                    "control cost and abuse",
                ],
            },
            {
                "heading": "Bilingual & Translate Mode",
                "items": [
                    "English + Hindi with a visible EN | HI toggle",
                    "Equivalent /en/ and /hi/ routing",
                    "Blog Translate Mode - auto-translated long content "
                    "labelled \u201cAuto-translated\u201d",
                    "Math / physics formulas kept safe (not broken by "
                    "translation)",
                ],
            },
            {
                "heading": "Blog, community submissions & social sync",
                "items": [
                    "Innovations Blog (CMS) - publish articles / experiments "
                    "from the admin dashboard",
                    "Moderated user submissions - \u201cSubmit Idea\u201d form into an "
                    "admin approval queue (direct live publish OFF)",
                    "Open Graph (OG) tags per post - title, summary & preview "
                    "image for WhatsApp / FB / links",
                    "Facebook & Instagram share / webhook automation on "
                    "publish",
                    "Snapchat-ready 9:16 card / caption export for one-click "
                    "posting",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Add, edit & remove projects, models, links & library "
                    "items - add new ones later yourself",
                    "Publish & manage blog posts and the submissions "
                    "approval queue",
                    "Manage pages, categories / tags and media",
                    "Manage bilingual content (EN / HI)",
                    "A guided walkthrough & handover so you can run it",
                ],
            },
            {
                "heading": "Accounts, ownership, handover & support",
                "items": [
                    "Domain, hosting and database registered under your "
                    "(the client's) email - ownership stays with you",
                    "SEO-friendly build (titles, meta, OG tags, sitemap) & "
                    "SSL (HTTPS)",
                    "Source files handed over to you via a GitHub repository "
                    "(full source code)",
                    "1 year of bug & error support included (things that "
                    "stop working)",
                    "Optional Annual Maintenance Contract (AMC) from year 2 "
                    "- \u20b93,000 / year (see terms)",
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
        "All accounts - domain, hosting and database - are registered under the client's own email address, so full ownership stays with the client; any paid plans or usage are billed directly to the client.",
        "AI API usage (e.g. Google AI Studio / API key billing) is the client's and is paid by the client; the key is secured behind a backend proxy with a hard monthly spending cap and rate limit to control cost.",
        "Source code and project files are handed over to the client via a GitHub repository on completion.",
        "1 year of support is included for bugs and errors only (things that stop working). It does NOT include new features, new pages, content changes or redesigns - these are quoted separately. No extra charge for genuine bug/error fixes during this period.",
        "Annual Maintenance Contract (AMC) is optional and, if taken from the second year onwards, is charged at \u20b93,000 per year.",
        "Website content, diagrams, models, images and the source text for translations are provided by the client; the client is responsible for the accuracy, licensing and compliance of all content and models shared in the library.",
        "Timelines begin once the content, logo, accounts access and advance payment are received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
