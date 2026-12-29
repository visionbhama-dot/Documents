"""
Bhama Vision - SwasthCart healthcare platform quotation.

SwasthCart brings six healthcare services into one app and website: doctor
booking, medicines with home delivery, lab tests, live hospital bed
availability, ambulance booking and an AI health assistant. The quote covers
the customer app (Android + iOS), the customer website, a super admin panel,
five partner panels (doctor, pharmacy, lab, hospital, ambulance operator) and
one field partner app, all on a single backend.

Pricing is a per-part breakdown (kept in one place below so the breakdown
section, the price box and the terms stay in sync). The backend has its own
line (part 10). Third-party costs are listed with indicative prices and are
not part of the total.

    python3 build_swasthcart_quote.py

Edit prices, features, client or terms below, then re-run.
"""

# ---------------------------------------------------------------------------
# Price breakdown (one place, used by the breakdown section, price box and
# terms).
# ---------------------------------------------------------------------------
PRICE_CUSTOMER_APP = 130000
PRICE_WEBSITE = 45000
PRICE_SUPER_ADMIN = 80000
PRICE_DOCTOR = 28000
PRICE_PHARMACY = 25000
PRICE_LAB = 22000
PRICE_HOSPITAL = 20000
PRICE_AMBULANCE = 32000
PRICE_FIELD_APP = 75000
PRICE_BACKEND = 90000

PARTS = [
    ("Customer app (Android + iOS)", PRICE_CUSTOMER_APP),
    ("Customer website", PRICE_WEBSITE),
    ("Super admin panel", PRICE_SUPER_ADMIN),
    ("Doctor panel", PRICE_DOCTOR),
    ("Pharmacy panel", PRICE_PHARMACY),
    ("Lab panel", PRICE_LAB),
    ("Hospital panel", PRICE_HOSPITAL),
    ("Ambulance operator panel", PRICE_AMBULANCE),
    ("Field partner app (Android)", PRICE_FIELD_APP),
    ("Backend, APIs & integrations", PRICE_BACKEND),
]
TOTAL = sum(p for _, p in PARTS)   # 547,000

# Milestone payments (30 / 30 / 20 / 20), shown with amounts in the terms.
PAY_30 = TOTAL * 30 // 100
PAY_20 = TOTAL * 20 // 100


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
    "company": "SwasthCart",
    "note": "Healthcare app + website: doctors, medicines, lab tests, beds, "
            "ambulance and AI bot",
}

REQUIREMENTS = {
    "title": "What's included & what's on the client's side",
    "left_label": "Delivered by Bhama Vision",
    "right_label": "On the client's side (not in the price)",
    "covered": [
        "Customer app for Android and iOS, and the customer website",
        "Super admin panel plus doctor, pharmacy, lab, hospital and "
        "ambulance operator panels",
        "Field partner app for riders, sample collectors and ambulance "
        "drivers",
        "Backend, database and APIs powering all of the above",
        "UI/UX design of every screen in the SwasthCart brand",
        "Integration and testing of every third-party service on the "
        "client's accounts",
        "Server set-up with SSL, Play Store and App Store submission, "
        "source code, admin logins, API documentation and a training "
        "session for the team",
        "90 days of post-launch bug & error support",
    ],
    "not_covered": [
        "Every third-party cost listed in this quotation: one-time, yearly "
        "and usage-based",
        "Medicine, lab test and hospital data, product photos and content "
        "(we provide Excel templates for bulk upload)",
        "Signing up doctors, pharmacies, labs, hospitals and ambulance "
        "operators as partners",
        "Drug licence, registrations and the legal text for policy pages",
        "A contact person who reviews designs and test builds on time",
        "Optional services listed in this quotation, and maintenance / "
        "AMC or new features after launch (quoted separately)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation.
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-102",
        "package": "Complete Healthcare Platform",
        "title": "SwasthCart - Healthcare App & Website",
        "subtitle": "Customer app (Android + iOS), customer website, super "
                    "admin panel, 5 partner panels and a field partner app",
        "price": TOTAL,
        "price_note": "one-time (design & development)",
        "timeline": "22-26 weeks",
        "summary": (
            "SwasthCart brings six healthcare services into one app and "
            "website: doctor booking, medicines with home delivery, lab "
            "tests, live hospital bed availability, ambulance booking and "
            "the SwasthCart AI bot. This quotation covers everything needed "
            "to run it as a working business, not just the screens a "
            "customer sees. Customers use the app or the website. Doctors, "
            "pharmacies, labs, hospitals and ambulance operators each get "
            "their own panel to handle the bookings that reach them. "
            "Delivery riders, sample collectors and ambulance drivers use "
            "one field partner app. The SwasthCart team runs the whole "
            "platform from the super admin panel. All of them run on one "
            "backend and database, so a booking made in the app appears "
            "straight away in the right partner's panel, and the customer "
            "sees each status change live. The price is a one-time design "
            "and development fee for ten parts, each priced separately. "
            "Third-party services such as hosting, payments, SMS, maps, "
            "video calls and AI usage are not part of this price. They are "
            "listed later in this quotation with what each is used for and "
            "its indicative cost, and are billed by the providers on the "
            "client's account."
        ),
        "sections": [
            {
                "heading": "How the platform works",
                "intro": (
                    "Every service follows the same path from the customer "
                    "to the partner and back, which is why the platform "
                    "needs a panel for each type of partner."
                ),
                "items": [
                    "A customer books a service in the app or on the "
                    "website and pays online, or chooses cash on delivery "
                    "for medicines.",
                    "The booking goes to the partner who fulfils it: a "
                    "doctor, pharmacy, lab, hospital or ambulance operator, "
                    "each working from their own login.",
                    "Work that needs someone on the road (medicine delivery, "
                    "home sample collection, an ambulance trip) is sent to "
                    "the nearest free rider, sample collector or driver in "
                    "the field partner app.",
                    "The customer gets a notification at every step: "
                    "accepted, packed, on the way, sample collected, report "
                    "ready, ambulance arriving.",
                    "The SwasthCart team approves partners, sets prices and "
                    "commissions, handles refunds and payouts, and watches "
                    "every order from the super admin panel.",
                ],
            },
            # ---------------- 1. Customer app ----------------
            {
                "heading": "1. Customer app (Android + iOS) - {}".format(
                    _r(PRICE_CUSTOMER_APP)),
                "intro": (
                    "The main product customers download. One app holds all "
                    "six services and is built from a single Flutter "
                    "codebase, so Android and iOS look and behave the same. "
                    "The features below are shared by every service; the "
                    "six sections after this one list what each service "
                    "adds."
                ),
                "items": [
                    "Login with mobile number and OTP; health profile with "
                    "age, gender, blood group, allergies and ongoing "
                    "conditions",
                    "Family members under one account, so a customer can "
                    "book for parents or children",
                    "Saved addresses with a map pin and current-location "
                    "detection; services shown only where the pincode is "
                    "covered",
                    "Home screen with service shortcuts, offers, banners, "
                    "health tips and recent bookings",
                    "Health locker: every prescription, lab report and "
                    "invoice in one place, downloadable and shareable",
                    "One 'My bookings' timeline across all services, with "
                    "live status, cancel and reschedule",
                    "Payment by UPI, card, net banking or wallet, coupon "
                    "codes, and refunds back to the original payment method",
                    "Push notifications for confirmations, reminders and "
                    "status changes; ratings and reviews after each service",
                    "Help centre with FAQs and support tickets",
                ],
            },
            {
                "heading": "Customer app: Doctor booking",
                "items": [
                    "Find doctors by speciality and filter by consultation "
                    "fee, experience, language, gender, rating and next "
                    "free time",
                    "Doctor profile with qualifications, registration "
                    "number, clinic address and timings, fee and patient "
                    "reviews",
                    "Slot calendar that shows only free times; book a "
                    "clinic visit or a video consultation",
                    "Pay the fee at booking, or pay at the clinic where the "
                    "doctor allows it",
                    "In-app video consultation with a waiting screen until "
                    "the doctor joins",
                    "Reminders before the appointment, and reschedule or "
                    "cancel within the doctor's cancellation window",
                    "The doctor's e-prescription lands in the health locker "
                    "with an 'Order these medicines' button",
                ],
            },
            {
                "heading": "Customer app: Medicines",
                "items": [
                    "Search by brand or salt name; product page with "
                    "composition, pack size, MRP, discount and manufacturer",
                    "Cheaper alternatives with the same salt suggested on "
                    "each product page",
                    "Prescription-only medicines are flagged and need a "
                    "prescription photo, PDF or one from the health locker",
                    "Order by prescription: upload it without searching, "
                    "and the pharmacist builds the cart for the customer to "
                    "approve",
                    "Cart with delivery charges and a free-delivery "
                    "threshold; pay online or cash on delivery",
                    "Live tracking from confirmed to packed, out for "
                    "delivery (rider on the map) and delivered",
                    "One-tap reorder, refill reminders for regular "
                    "medicines, and return requests for damaged or wrong "
                    "items",
                ],
            },
            {
                "heading": "Customer app: Lab tests",
                "items": [
                    "Single tests and health packages by category, such as "
                    "diabetes, thyroid and full body, with preparation "
                    "instructions like fasting",
                    "Compare the same test across partner labs by price, "
                    "NABL accreditation and report time",
                    "Choose home sample collection or a lab visit, then a "
                    "date and time slot",
                    "Track the sample collector on the way and get notified "
                    "once the sample is collected",
                    "Report PDF delivered to the app and saved to the "
                    "health locker",
                    "Expert advice: book a doctor to explain the report, "
                    "with the report attached to the booking",
                ],
            },
            {
                "heading": "Customer app: Free beds",
                "items": [
                    "Nearby hospitals on a list and a map with live counts "
                    "of free General, ICU, Oxygen and Ventilator beds",
                    "Filter by bed type, distance, government or private, "
                    "and accepted insurance or government schemes",
                    "Each count shows when the hospital last updated it",
                    "Hospital page with departments, facilities, photos, "
                    "contact numbers and directions",
                    "Bed request with patient details; the hospital accepts "
                    "or declines and the customer is notified",
                    "One-tap call to the hospital, or book an ambulance to "
                    "that hospital directly",
                ],
            },
            {
                "heading": "Customer app: Ambulance",
                "items": [
                    "Emergency button that books the nearest free ambulance "
                    "at the current location in two taps",
                    "Scheduled trips for non-emergencies such as discharge, "
                    "dialysis or check-ups",
                    "Choice of basic life support, advanced life support "
                    "(ICU-equipped) or patient transport vehicles",
                    "Fare estimate before booking, based on distance and "
                    "vehicle type",
                    "Live tracking with driver name, vehicle number, "
                    "arrival time and a call-driver button",
                    "Share the live trip with family; receipt after the "
                    "trip",
                    "Care at home: request a nurse, attendant or "
                    "physiotherapist visit, which the SwasthCart team "
                    "confirms and assigns",
                ],
            },
            {
                "heading": "Customer app: SwasthCart AI bot",
                "intro": (
                    "A chat assistant that asks, explains and points the "
                    "way. It gives general health information and guides "
                    "the customer to the right service; it does not "
                    "diagnose or prescribe."
                ),
                "items": [
                    "Chats in English and Hindi, inside the app and on the "
                    "website",
                    "Asks follow-up questions about symptoms and explains in "
                    "plain language what they may relate to",
                    "Suggests the right doctor speciality, a relevant lab "
                    "test or the nearest free bed, with a button to book it",
                    "Explains what a medicine is used for and what common "
                    "lab report terms mean",
                    "Answers 'where is my order' style questions by reading "
                    "the customer's own bookings",
                    "Emergency words such as chest pain or breathing "
                    "difficulty bring up the ambulance button at once",
                    "Medical disclaimer in every chat; past chats saved for "
                    "the customer",
                ],
            },
            # ---------------- 2. Website ----------------
            {
                "heading": "2. Customer website - {}".format(
                    _r(PRICE_WEBSITE)),
                "intro": (
                    "All six services from the customer app, in the "
                    "browser, using the same accounts, bookings and backend. "
                    "Nothing is built twice, so this price covers the web "
                    "screens and the parts that only matter on the web, "
                    "mainly being found on Google."
                ),
                "items": [
                    "Responsive website for mobile, tablet and desktop, "
                    "built with Next.js for fast loading",
                    "A search-friendly page for every medicine, lab test, "
                    "doctor, speciality and hospital, so each can rank on "
                    "Google",
                    "City and area pages for local searches such as "
                    "'cardiologist in [city]' or 'blood test at home in "
                    "[city]'",
                    "Health blog with categories and doctor author profiles, "
                    "written from the super admin panel",
                    "Drag-and-drop prescription upload and a desktop "
                    "checkout",
                    "'Join as a partner' forms for doctors, pharmacies, "
                    "labs, hospitals and ambulance operators, feeding the "
                    "admin approval queue",
                    "Policy pages needed by payment gateways and app stores: "
                    "privacy, terms, refund and cancellation, shipping and "
                    "grievance officer",
                    "App download banners and links that open the app when "
                    "it is installed",
                    "Sitemap, schema markup, meta tags, Google Analytics and "
                    "Meta Pixel set-up",
                ],
            },
            # ---------------- 3. Super admin ----------------
            {
                "heading": "3. Super admin panel - {}".format(
                    _r(PRICE_SUPER_ADMIN)),
                "intro": (
                    "The control room for the SwasthCart team. Every "
                    "customer, partner, booking and payment is visible here. "
                    "Staff logins are limited to the sections each person "
                    "needs."
                ),
                "items": [
                    "Dashboard with today's bookings, revenue, active "
                    "partners and pending approvals, and charts by day, week "
                    "and month",
                    "Partner verification: check medical registrations, "
                    "drug licences, NABL certificates, hospital registration, "
                    "vehicle RC and driving licences, then approve, reject "
                    "or suspend",
                    "Medicine catalog by single entry or Excel upload, with "
                    "salt, MRP, category, images and a prescription-required "
                    "flag; restricted (Schedule X) items blocked from sale",
                    "Master lists for lab tests and packages, specialities, "
                    "bed types and ambulance types",
                    "Cities, service areas and pincodes; delivery charges "
                    "per area; ambulance fare per km by vehicle type",
                    "Every booking from all six services in one list, with "
                    "status override, reassignment to another partner and "
                    "cancellation",
                    "Full or partial refunds sent back through the payment "
                    "gateway",
                    "Commission by partner type or by individual partner; "
                    "settlement reports of what each partner has earned and "
                    "is owed; payouts marked as paid",
                    "Customer list with booking history, block and unblock, "
                    "and support ticket replies",
                    "Coupons: flat or percentage, per service, first order, "
                    "minimum value, usage limits and expiry",
                    "Content: app banners, health tips, blog, FAQs and push "
                    "notification campaigns to all or selected customers",
                    "AI bot controls: read conversations, edit the answers "
                    "it uses, and manage the emergency word list",
                    "Live map of riders, sample collectors and ambulances on "
                    "duty",
                    "Staff roles (operations, pharmacist, support, accounts) "
                    "with an activity log of who changed what",
                    "Excel exports: sales by service, partner performance, "
                    "cancellations and a GST summary",
                ],
            },
            # ---------------- 4. Doctor panel ----------------
            {
                "heading": "4. Doctor panel - {}".format(_r(PRICE_DOCTOR)),
                "intro": (
                    "A web panel for doctors and clinics that also works in "
                    "a phone browser, used to manage availability, "
                    "consultations and prescriptions."
                ),
                "items": [
                    "Profile: qualifications, specialities, registration "
                    "number, languages, clinic address, photos, and separate "
                    "clinic and video fees",
                    "Weekly schedule with slot length, breaks and separate "
                    "clinic and video hours; leave days block bookings "
                    "automatically",
                    "Today's appointments with reason for visit and any "
                    "reports the patient chose to share",
                    "Start video consultations from the panel; mark visits "
                    "completed or no-show",
                    "E-prescription writer with medicine search, dosage, "
                    "duration, advice and tests to do, sent as a PDF in the "
                    "format India's Telemedicine Practice Guidelines require",
                    "Patient history of past visits and prescriptions with "
                    "this doctor",
                    "Earnings with commission deducted and payouts received; "
                    "patient reviews",
                ],
            },
            # ---------------- 5. Pharmacy panel ----------------
            {
                "heading": "5. Pharmacy panel - {}".format(
                    _r(PRICE_PHARMACY)),
                "intro": (
                    "Where the pharmacist receives medicine orders, checks "
                    "prescriptions and gets orders out for delivery."
                ),
                "items": [
                    "New order alerts with sound; accept, or reject with a "
                    "reason",
                    "Prescription check with the prescription shown beside "
                    "the cart: approve, reject, or edit quantities and "
                    "substitutes and send back to the customer for approval",
                    "Build the cart for 'order by prescription' uploads",
                    "Stock and price list: in or out of stock, selling "
                    "price and discount, with bulk update by Excel",
                    "Printable GST invoice and packing label for each order",
                    "Hand-over: request a rider from the field partner app "
                    "or mark self-delivery, and confirm pickup",
                    "Order history, customer returns, and daily sales and "
                    "settlement reports",
                    "Store profile with drug licence number, pharmacist "
                    "registration, opening hours and pincodes served",
                ],
            },
            # ---------------- 6. Lab panel ----------------
            {
                "heading": "6. Lab panel - {}".format(_r(PRICE_LAB)),
                "intro": (
                    "For partner labs and diagnostic centres to run test "
                    "bookings, home collections and reports."
                ),
                "items": [
                    "Lab profile with NABL accreditation, address, timings, "
                    "home collection areas and report turnaround time",
                    "Pick tests from the master catalog and set the lab's "
                    "own price and discount",
                    "Daily slot capacity so the lab cannot be overbooked",
                    "Bookings by date and slot, with home collections and "
                    "lab visits shown separately",
                    "Assign home collections to the lab's own sample "
                    "collectors or request one from SwasthCart, and follow "
                    "collection status",
                    "Upload the report PDF against the booking; the customer "
                    "is notified instantly",
                    "Earnings and settlement report",
                ],
            },
            # ---------------- 7. Hospital panel ----------------
            {
                "heading": "7. Hospital panel - {}".format(
                    _r(PRICE_HOSPITAL)),
                "intro": (
                    "For hospitals to publish live bed availability and "
                    "handle the bed requests and incoming patients that "
                    "come through SwasthCart. Free beds is only useful if "
                    "the counts are fresh, so this panel is designed to make "
                    "updating them quick."
                ),
                "items": [
                    "Bed inventory by ward and bed type (General, ICU, "
                    "Oxygen, Ventilator and any others the hospital adds) "
                    "with total and occupied counts",
                    "One-screen quick update that busy staff can do from a "
                    "phone in seconds",
                    "Reminders when counts have not been updated for a set "
                    "number of hours",
                    "Bed requests with patient name, condition, bed type and "
                    "expected arrival; accept, decline or offer another bed "
                    "type",
                    "Accepted requests hold the bed for a set time, then "
                    "release it automatically",
                    "Alerts when an ambulance booked through SwasthCart is "
                    "bringing a patient to this hospital",
                    "Hospital profile: departments, facilities, accepted "
                    "insurance and government schemes, photos and contacts",
                    "Several staff logins per hospital, with a history of "
                    "who changed which count and when",
                    "Reports on occupancy and on requests received, "
                    "accepted and declined",
                ],
            },
            # ---------------- 8. Ambulance operator panel ----------------
            {
                "heading": "8. Ambulance operator panel - {}".format(
                    _r(PRICE_AMBULANCE)),
                "intro": (
                    "For ambulance owners and agencies to manage their "
                    "vehicles, drivers and trips in real time."
                ),
                "items": [
                    "Fleet list with vehicle type, registration number, "
                    "equipment and documents (RC, insurance, fitness), with "
                    "expiry reminders",
                    "Driver list with licences, each driver linked to a "
                    "vehicle",
                    "Live fleet map showing every vehicle as free, on a "
                    "trip or offline",
                    "Trip requests auto-assigned to the nearest free "
                    "vehicle, with manual assignment by the operator when "
                    "needed",
                    "Trip monitoring with route, pickup and drop times, "
                    "delays and full trip history",
                    "Fares, waiting charges and night charges within the "
                    "limits set by SwasthCart",
                    "Earnings per vehicle and driver, cash collected by "
                    "drivers, and settlement reports",
                ],
            },
            # ---------------- 9. Field partner app ----------------
            {
                "heading": "9. Field partner app (Android) - {}".format(
                    _r(PRICE_FIELD_APP)),
                "intro": (
                    "One Android app for everyone who works on the road. "
                    "After login it shows only the screens for that "
                    "person's role: delivery rider, sample collector or "
                    "ambulance driver. Location is shared only while the "
                    "person is on duty."
                ),
                "items": [
                    "All roles: OTP login, document upload for verification, "
                    "on-duty / off-duty switch, loud job alerts, accept or "
                    "decline within a time limit",
                    "All roles: turn-by-turn navigation through Google Maps, "
                    "call the customer, and daily and weekly earnings with "
                    "cash-in-hand",
                    "All roles: live location sent during every job, even "
                    "with the screen off, so customers and operators can "
                    "track it",
                    "Delivery rider: pickup check at the pharmacy, delivery "
                    "confirmed with the customer's OTP, cash collection, "
                    "photo proof and failed-delivery reasons",
                    "Sample collector: the day's home collections with "
                    "patient and test details, fasting check, sample marked "
                    "collected with a tube photo or barcode, drop at the lab",
                    "Ambulance driver: emergency trip alert, navigate to the "
                    "patient, one-tap status (arrived, patient on board, "
                    "reached hospital), fare and cash collection",
                    "Built to run smoothly on budget Android phones",
                ],
            },
            # ---------------- Backend ----------------
            # ---------------- 10. Backend ----------------
            {
                "heading": "10. Backend, APIs & integrations - {}".format(
                    _r(PRICE_BACKEND)),
                "intro": (
                    "The engine behind all nine apps and panels: one "
                    "database, one set of APIs, and the background jobs that "
                    "keep every booking, payment and location in sync. It is "
                    "the largest single piece of work in the project."
                ),
                "items": [
                    "Database design for customers, partners, catalog, "
                    "bookings, payments, settlements and audit logs",
                    "Secure REST APIs with role-based access, so each "
                    "partner sees only their own bookings and patients",
                    "Real-time updates (WebSockets) for booking status, new "
                    "job alerts and live location tracking",
                    "Booking engine that prevents double-booking of doctor "
                    "slots, lab slots and beds",
                    "Assignment of the nearest free rider, sample collector "
                    "or ambulance from live locations, with manual fallback",
                    "Scheduled jobs: appointment and refill reminders, "
                    "release of expired bed holds, stale bed-count alerts "
                    "and daily settlement calculations",
                    "One notification service that sends push, SMS and "
                    "email for every event",
                    "Payment gateway integration with payment confirmation, "
                    "refunds and partner settlement records",
                    "Encrypted storage for prescriptions and reports, opened "
                    "only through private, time-limited links",
                    "Server set-up on the client's cloud account with SSL, "
                    "firewall, domain connection, daily backups, monitoring "
                    "and error logging",
                    "Integration and end-to-end testing of every "
                    "third-party service listed below, plus API "
                    "documentation for future development",
                ],
            },
            # ---------------- Third-party costs ----------------
            {
                "heading": "Third-party costs not covered: one-time & yearly",
                "intro": (
                    "None of the costs in this and the next section are "
                    "part of the {} development price. We set up and "
                    "connect each service, but the accounts are opened in "
                    "SwasthCart's name and paid to the providers directly. "
                    "Prices are indicative at the time of quoting, exclude "
                    "GST unless stated, and may change."
                ).format(_r(TOTAL)),
                "items": [
                    "D-U-N-S number from Dun & Bradstreet: free for app "
                    "store use, but it can take up to 30 days, so it should "
                    "be applied for first. Both app stores need it for an "
                    "organisation account.",
                    "Google Play developer account: US$25 one-time (about "
                    "\u20b92,200). Health and medical apps must be published "
                    "from an organisation account, not a personal one.",
                    "Apple Developer Program: \u20b98,700 per year (US$99), "
                    "in the company's name. Apple accepts healthcare apps "
                    "only from a registered organisation.",
                    "SMS DLT registration: about \u20b95,900 including GST "
                    "on one telecom operator portal. TRAI requires it before "
                    "any business SMS, including OTPs, can be delivered in "
                    "India.",
                    "Domain name for the website and app links: about "
                    "\u20b9800-1,500 per year.",
                ],
            },
            {
                "heading": "Third-party costs not covered: monthly & usage",
                "intro": (
                    "These grow with the number of customers and bookings. "
                    "The figures below are what a new platform typically "
                    "pays at launch."
                ),
                "items": [
                    "Cloud server, database, file storage and backups "
                    "(DigitalOcean or AWS): about \u20b95,000-8,000 per "
                    "month at launch, rising with traffic.",
                    "Payment gateway (Razorpay or Cashfree): Razorpay's "
                    "standard fee is 2% + GST per successful payment, and 3% "
                    "for Amex, Diners, international, EMI and corporate "
                    "cards. There is no setup fee or yearly charge. Split "
                    "settlements to partners can carry an extra charge.",
                    "SMS for OTPs and alerts (MSG91 or similar): about "
                    "\u20b90.16-0.25 per SMS + GST, cheaper at higher "
                    "volumes.",
                    "Maps, address search, distance and routes (Google Maps "
                    "Platform or Ola Maps): Google gives a free monthly "
                    "quota for each service (around 10,000 calls for many "
                    "core services), then bills per 1,000 calls. Live "
                    "tracking and address search use the most.",
                    "Video consultations (Agora or ZEGOCLOUD): Agora gives "
                    "10,000 free minutes a month, then US$3.99 per 1,000 HD "
                    "video minutes per participant. A 15-minute doctor call "
                    "with two people uses 30 minutes, about \u20b911.",
                    "AI model for the SwasthCart AI bot (Google Gemini or "
                    "OpenAI): billed by usage. Gemini 2.5 Flash costs "
                    "US$0.30 per million input tokens and US$2.50 per "
                    "million output tokens, roughly \u20b90.10-0.50 per bot "
                    "reply depending on chat length.",
                    "Transactional email (Amazon SES or Brevo): about "
                    "US$0.10 per 1,000 emails on Amazon SES.",
                    "Push notifications (Firebase Cloud Messaging): free.",
                ],
            },
            {
                "heading": "Optional services (can be added later)",
                "intro": (
                    "SwasthCart may want these as the business grows. Each "
                    "is quoted separately when needed and has its own "
                    "third-party fee."
                ),
                "items": [
                    "WhatsApp order and appointment updates through the "
                    "official WhatsApp Business API (Meta's per-message "
                    "charges plus a provider fee)",
                    "Masked calling, so riders, drivers and customers do "
                    "not see each other's phone numbers (e.g. Exotel)",
                    "Stock and price sync with the pharmacy's billing "
                    "software (e.g. Marg ERP)",
                    "A ready-made medicine database with salts, prices and "
                    "images from a data provider, instead of entering it by "
                    "hand",
                    "Partner lab APIs (e.g. Thyrocare) for automatic "
                    "booking and report sync",
                ],
            },
            {
                "heading": "Licences & compliance (client's side)",
                "intro": (
                    "The platform is built to support these requirements. "
                    "Holding the licences and approving the legal text is "
                    "the client's responsibility."
                ),
                "items": [
                    "A valid drug licence and a registered pharmacist for "
                    "selling medicines; licence numbers are shown in the app "
                    "and on the website",
                    "Doctors registered with the National Medical Commission "
                    "or a State Medical Council; the doctor panel records "
                    "and displays the number",
                    "Consent screens, privacy settings and data-deletion "
                    "requests in line with India's Digital Personal Data "
                    "Protection Act, 2023 (policy text from the client's "
                    "legal adviser)",
                    "Health app declarations on Google Play and Apple's "
                    "medical app review",
                ],
            },
            {
                "heading": "Delivery plan",
                "items": [
                    "Weeks 1-3: screen designs for the apps, website and "
                    "panels, plus database and API design, shared for "
                    "sign-off. In parallel, SwasthCart applies for the "
                    "D-U-N-S number, app store accounts and SMS DLT, as "
                    "these take the longest to approve",
                    "Weeks 4-10: backend, super admin panel, customer app "
                    "with medicines and doctor booking, pharmacy and doctor "
                    "panels",
                    "Weeks 11-17: lab tests, free beds and ambulance in the "
                    "customer app; lab, hospital and ambulance operator "
                    "panels; field partner app",
                    "Weeks 18-21: customer website, AI bot, video "
                    "consultation and the remaining integrations",
                    "Weeks 22-26: testing on real devices, a beta with the "
                    "client's team and a few partners, fixes, store "
                    "submission and go-live",
                ],
            },
            {
                "heading": "Price breakdown",
                "items": [
                    "{}. {}: {}".format(i + 1, name, _r(price))
                    for i, (name, price) in enumerate(PARTS)
                ] + [
                    "Total one-time design & development: {}".format(
                        _r(TOTAL)),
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
    "payment": "30% advance to start ({a}), 30% on design sign-off and "
               "backend set-up ({a}), 20% at beta / UAT ({b}), 20% on final "
               "delivery and store submission ({b}), or as mutually agreed."
               .format(a=_r(PAY_30), b=_r(PAY_20)),
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the "
        "design & development work quoted.",
        "The total of {} is the sum of the ten parts in the price "
        "breakdown. Part 10 (backend, APIs & integrations) is used by every "
        "app and panel, so it stays in any reduced scope.".format(_r(TOTAL)),
        "No third-party cost is included in the {}. Third-party services, "
        "accounts and registrations are in the client's name and paid by "
        "the client to the providers.".format(_r(TOTAL)),
        "90 days of post-launch support covers bugs and errors only. New "
        "features, content changes, OS-version upgrades and maintenance / "
        "AMC are quoted separately.",
        "Timelines begin once the content, brand assets, account access and "
        "advance payment are received, and depend on timely feedback and "
        "app store review times.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
