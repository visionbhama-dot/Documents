"""
Bhama Vision - seller tools website quotation (growupcommerc.netlify.app style).

A browser-based tools website for online sellers: a marketplace shipping-
label studio (crop label PDFs per marketplace and export print-ready thermal
sizes), PDF utilities (merge / split / compress) and image optimisation - all
processed locally in the browser - plus a blog and an admin panel to manage
the website content and blogs. Hosting is on a free tier; the domain is
arranged by the client (not included). Includes 1 year of bug & error support
only. Reuses the Bhama Vision quotation renderer:

    python3 build_seller_tools_website_quote.py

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
    "note": "Seller tools website (growupcommerc.netlify.app style) with admin panel & blog",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Browser-based tools website for online sellers (responsive)",
        "Label Studio - crop marketplace shipping-label PDFs",
        "Marketplace selection (Amazon, Flipkart, Meesho, Myntra, etc.)",
        "Thermal export - 4x6 / 3x5 or 4-up on A4",
        "PDF utilities - merge, split & compress",
        "Image optimisation utility",
        "Local in-browser processing (private, no file upload)",
        "Blog (CMS) + admin panel to manage website & blogs",
        "SEO-friendly build, SSL & responsive design",
        "1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Barcode / SKU detection, courier-wise sorting (future add-on)",
        "True PDF encryption / password protection engine (add-on)",
        "Website content, images & blog copy (provided by the client)",
        "New tools / features beyond this scope (quoted separately)",
        "Paid APIs, plugins or services; ongoing SEO / marketing",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-097",
        "package": "Seller Tools Website + Admin",
        "title": "Seller Tools Website",
        "subtitle": "Browser-based seller tools (label studio + PDF & image utilities) with blog & admin panel",
        "price": 8000,
        "price_note": "one-time (design & development)",
        "timeline": "10-14 working days",
        "summary": (
            "A fast, browser-based tools website for online sellers, in the "
            "style of growupcommerc.netlify.app, that helps sellers prepare "
            "shipping labels and work with PDFs and images in one place. The "
            "centrepiece is a Label Studio: a seller picks their marketplace "
            "(Amazon, Flipkart, Meesho, Snapdeal, Myntra, Ajio or manual), "
            "uploads a shipping-label PDF, chooses a crop region (full page, "
            "top / bottom / left / right, Flipkart label-only or a custom "
            "manual crop) and downloads a print-ready document in thermal "
            "sizes (4x6-inch, 3x5-inch or four labels on an A4 sheet). "
            "Alongside it are all-in-one PDF utilities (merge, split, "
            "compress) and an image-optimisation tool. All processing "
            "happens locally in the visitor's browser, so files are private "
            "and nothing is uploaded to a server. The site also includes a "
            "\u201cwhy us\u201d section, a simple 3-step workflow, an FAQ and a blog. "
            "An admin panel lets you manage the website content and publish "
            "blog posts yourself. The build is responsive and SEO-friendly, "
            "hosting is on a free tier, and it comes with 1 year of bug & "
            "error support. The domain is arranged by you and we will help "
            "connect it."
        ),
        "sections": [
            {
                "heading": "Label Studio (shipping labels)",
                "items": [
                    "Upload a shipping-label PDF (multi-page supported)",
                    "Marketplace selection - Amazon, Flipkart, Meesho, "
                    "Snapdeal, Myntra, Ajio or manual",
                    "Crop controls - full page, top, bottom, left, right, "
                    "Flipkart label-only, or a custom manual crop",
                    "Thermal output - 4x6-inch or 3x5-inch pages, or four "
                    "labels arranged on an A4 sheet",
                    "Optional page numbers on labels",
                    "Local in-browser processing - files are not sent to a "
                    "server (privacy by design)",
                    "Clear preview so sellers verify each barcode before "
                    "printing",
                ],
            },
            {
                "heading": "PDF & image utilities",
                "items": [
                    "Merge PDFs - combine multiple files into one",
                    "Split PDF - separate pages / ranges",
                    "Compress PDF - reduce file size",
                    "Image optimisation - compress / resize product images",
                    "Drag-and-drop uploads with a simple, guided workflow",
                    "All utilities process files locally in the browser",
                ],
            },
            {
                "heading": "Site content & blog",
                "items": [
                    "Home / hero with value proposition & marketplace logos",
                    "\u201cWhy us\u201d feature highlights & a 3-step workflow section",
                    "FAQ section",
                    "Blog (CMS) to publish articles & seller guides",
                    "Contact / enquiry form + WhatsApp click-to-chat",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with dashboard",
                    "Manage website content, sections & homepage banners",
                    "Write, edit & publish blog posts",
                    "Manage FAQ entries",
                    "Manage SEO titles & meta per page",
                    "View enquiries received through the site",
                    "A short walkthrough so you are comfortable using it",
                ],
            },
            {
                "heading": "SEO, hosting, support & delivery",
                "items": [
                    "SEO-friendly build - titles, meta, clean URLs & sitemap",
                    "SSL (HTTPS) configuration",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Hosting set up on a free tier (ideal for browser-based "
                    "tools); help connecting your domain",
                    "1 year of bug & error support after launch",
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
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included on a free tier and we will help connect the domain.",
        "The tools process files locally in the visitor's browser; crop profiles are calibrated for standard marketplace layouts, and sellers must preview and verify every barcode before bulk printing.",
        "Automatic barcode / SKU detection, courier-wise sorting and a true PDF encryption (password) engine are not included in this scope and can be quoted separately as advanced add-ons.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover new tools / features, content changes or redesigns.",
        "Website content, images and blog copy are provided by the client.",
        "Timelines begin once the content, logo and advance payment are received.",
        "Hosting is provided on a free tier; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
