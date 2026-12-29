"""
Bhama Vision - GMB Official Scraper Tool quotation.

A Windows desktop tool that collects Google Maps business listings (Google
Business Profiles) anywhere in India and exports them as lead lists, with
targeting by niche, pincode, place, rating and more. Runs on the client's
PC, so there is no server or hosting cost. One-time Rs 12,000 with 1 year of
bug & error support.

Reuses the Bhama Vision quotation renderer:

    python3 build_gmb_scraper_quote.py

Edit price, features, client or terms below, then re-run.
"""

PRICE = 12000

# Milestone payments (40 / 30 / 30), shown with amounts in the terms.
PAY_40 = PRICE * 40 // 100
PAY_30 = PRICE * 30 // 100


def _r(n):
    return "\u20b9{:,}".format(int(n))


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

CLIENT = {
    "name": "Prospective Client",
    "company": "Confidential",
    "note": "All-India Google Maps business data scraper with filters",
}

REQUIREMENTS = {
    "title": "What's included & what's on the client's side",
    "left_label": "Included in this package",
    "right_label": "On the client's side",
    "covered": [
        "Windows desktop tool with a one-click installer",
        "Built-in directory of every Indian pincode, district and state",
        "Niche, location and lead-quality filters",
        "Name, phone, website, address, rating, reviews and more for "
        "every business, plus emails and social links from its website",
        "Pause / resume, auto-save, duplicate removal and job queue",
        "Excel and CSV export with job history",
        "Remote installation, a walkthrough session, source code and full "
        "ownership",
        "1 year of bug & error support",
    ],
    "not_covered": [
        "A Windows 10 / 11 PC or laptop with stable internet (8 GB RAM "
        "recommended for all-India runs)",
        "A proxy service for very large or round-the-clock runs (optional, "
        "billed by the proxy provider)",
        "An email verification service, if found emails are to be "
        "verified before campaigns (optional)",
        "How the collected data is used (see terms)",
        "A web or multi-user version, or new features (quoted separately)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation.
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-103",
        "package": "All-India GMB Scraper Tool",
        "title": "GMB Official Scraper Tool",
        "subtitle": "Google Maps business data tool for all of India, with "
                    "filters for niche, pincode, place, rating and more",
        "price": PRICE,
        "price_note": "one-time (design & development)",
        "timeline": "10-14 working days",
        "summary": (
            "A Windows desktop tool that collects business listings from "
            "Google Maps (Google Business Profiles) anywhere in India and "
            "turns them into ready-to-use lead lists. You choose a niche "
            "such as dentists, CAs or gyms, choose where to search (one "
            "pincode, a city, a district, a state or every pincode in "
            "India) and set filters such as rating, number of reviews and "
            "whether the business has a website. The tool then searches "
            "area by area, opens each listing, collects the business name, "
            "phone, website, address, rating, reviews and more, removes "
            "duplicates and exports everything to Excel or CSV. It runs on "
            "your own PC, so there is no server, hosting or monthly "
            "subscription, and long all-India runs can be paused and "
            "resumed. The one-time price of {} includes installation, a "
            "walkthrough, the source code and 1 year of bug & error "
            "support.".format(_r(PRICE))
        ),
        "sections": [
            {
                "heading": "How the tool works",
                "intro": (
                    "Google Maps shows only around 120 results for a single "
                    "search. To reach every business in a large area, the "
                    "tool splits the job into one search per pincode and "
                    "keyword, then merges the results into one clean list."
                ),
                "items": [
                    "Step 1: enter the niche, e.g. 'dentist' or 'interior "
                    "designer'.",
                    "Step 2: pick the area: a pincode, a city, a district, "
                    "a state or all of India.",
                    "Step 3: set filters such as minimum rating, number of "
                    "reviews, or 'no website'.",
                    "Step 4: press Start. The tool searches each pincode, "
                    "opens every listing and saves its details as it goes.",
                    "Step 5: review the results in the tool and export them "
                    "to Excel or CSV.",
                ],
            },
            {
                "heading": "Targeting by niche",
                "items": [
                    "Search any business type by keyword, such as CA, gym, "
                    "PG, coaching centre or salon",
                    "Built-in list of popular Google Maps categories to pick "
                    "from",
                    "Several keywords in one job, e.g. 'dentist, dental "
                    "clinic, orthodontist', merged into one list",
                    "Category match filter that drops results whose Google "
                    "category doesn't match the niche, since Google often "
                    "mixes in nearby categories",
                    "Include or exclude words in the business name, e.g. "
                    "exclude 'hospital' when searching for clinics",
                ],
            },
            {
                "heading": "Targeting by location (all of India)",
                "intro": (
                    "Every Indian pincode is built into the tool, mapped to "
                    "its area, district and state using India Post's public "
                    "pincode directory. No location list has to be prepared "
                    "by hand."
                ),
                "items": [
                    "Choose a state, district or city, and the tool selects "
                    "all of its pincodes automatically",
                    "Enter pincodes directly: one, a pasted list from Excel, "
                    "or an uploaded CSV file",
                    "Type any place name, such as 'Andheri West, Mumbai' or "
                    "'Sector 18, Noida'",
                    "All-India mode runs a niche across every pincode in the "
                    "country as one job",
                    "Each result is tagged with its pincode, city, district "
                    "and state for easy sorting",
                ],
            },
            {
                "heading": "Lead filters",
                "intro": (
                    "Filters can be set before a run, so only matching "
                    "businesses are saved, or applied afterwards to results "
                    "already collected."
                ),
                "items": [
                    "Rating range, e.g. 4.0 and above for quality "
                    "partners, or below 3.5 for businesses that need "
                    "reputation help",
                    "Minimum and maximum number of reviews",
                    "Has a website / has no website, useful for selling "
                    "website or digital marketing services",
                    "Has a phone number / has no phone number",
                    "Claimed / unclaimed Google profile, useful for selling "
                    "GMB management and local SEO services",
                    "Skip businesses marked permanently or temporarily "
                    "closed",
                ],
            },
            {
                "heading": "Data collected for every business",
                "items": [
                    "Business name, main category and other categories",
                    "Phone number, cleaned into a standard 10-digit format "
                    "ready for a CRM or dialler",
                    "Website, full address and pincode",
                    "Rating and total number of reviews",
                    "Google Maps link, latitude and longitude",
                    "Opening hours, business status and claimed / unclaimed "
                    "status",
                    "Optional website scan: email addresses and Facebook, "
                    "Instagram, LinkedIn and YouTube links found on the "
                    "business's own website",
                ],
            },
            {
                "heading": "Running large jobs",
                "intro": (
                    "An all-India job can take many hours, so the tool is "
                    "built to keep going without being watched."
                ),
                "items": [
                    "Start, pause, resume and stop, with live progress: "
                    "pincodes done and remaining, businesses found, time "
                    "taken",
                    "Every result is saved the moment it's collected; after "
                    "an internet drop, crash or PC restart, the job resumes "
                    "where it stopped",
                    "Duplicates removed automatically, so a business found "
                    "from neighbouring pincodes or several keywords appears "
                    "only once",
                    "Adjustable speed with random, human-like pauses to "
                    "lower the chance of Google slowing the searches down",
                    "Failed searches retried automatically, with a log of "
                    "anything skipped",
                    "Job queue to line up several jobs and run them one "
                    "after another, e.g. overnight",
                    "Optional proxy support for very large runs",
                ],
            },
            {
                "heading": "Results & export",
                "items": [
                    "Results table inside the tool with search, sort and "
                    "filter",
                    "Export to Excel (.xlsx) or CSV, choosing which columns "
                    "to include",
                    "One file for the whole job, or one sheet per city or "
                    "district",
                    "Job history to reopen and re-export any past run",
                ],
            },
            {
                "heading": "Technology, delivery & support",
                "items": [
                    "Windows 10 / 11 desktop app with a one-click installer, "
                    "running on your PC with no server or hosting cost",
                    "Built in Python on a real Chrome browser engine "
                    "(Playwright), so the data matches what Google Maps "
                    "shows",
                    "Simple interface that needs no coding or technical "
                    "knowledge",
                    "Remote installation on your PC and a walkthrough "
                    "session",
                    "Source code and full ownership handed over on delivery",
                    "1 year of bug & error support, including updates if "
                    "Google changes its Maps page and the tool stops "
                    "collecting data",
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

TERMS = {
    "validity_days": 15,
    "payment": "40% advance to start ({a}), 30% at midway ({b}), 30% on "
               "delivery ({b}), or as mutually agreed."
               .format(a=_r(PAY_40), b=_r(PAY_30)),
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the "
        "work quoted. There is no monthly subscription and no per-search "
        "charge from our side.",
        "The tool collects what businesses publicly show on Google Maps. "
        "Google decides what each listing shows, so not every business will "
        "have a phone number, website or email.",
        "Email addresses are not shown on Google Maps; the tool looks for "
        "them on the business's own website when it has one.",
        "Google can temporarily slow down very heavy searching. The tool "
        "slows down and retries on its own; the time a job takes depends "
        "on its size, the internet connection and Google's limits.",
        "The client is responsible for how the collected data is used, "
        "including Google's terms of service, India's Digital Personal Data "
        "Protection Act, 2023 and TRAI rules on commercial calls and "
        "messages (DND).",
        "GMB Official Scraper Tool is an independent tool and is not made, "
        "endorsed or affiliated with Google.",
        "1 year support covers bugs and errors, including updates when "
        "Google changes its Maps page. It does not cover new features or "
        "redesigns.",
        "Timelines begin once the advance payment is received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
