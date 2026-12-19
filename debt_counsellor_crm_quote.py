"""
Bhama Vision - Debt Counsellor website + Super Admin CRM quotation.

A public, lead-generating debt-counselling / borrower legal-consultancy
website (in the style of counselbridge.in) plus a Super Admin CRM with team
member logins, where the super admin assigns leads to any team member and the
whole team works leads through a pipeline (new -> contacted -> onboarded ->
closed), with customers and KYC management. Reuses the Bhama Vision quotation
renderer:

    python3 build_debt_counsellor_crm_quote.py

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
    "name": "Debt Counselling Services",
    "company": "Debt Counselling Services (Prospective Client)",
    "note": "Debt-counselling website + Super Admin CRM with team login (counselbridge.in style)",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Public lead-generating website (counselbridge.in-style)",
        "Service, rights & process sections + FAQ + callback CTA",
        "Lead capture forms feeding directly into the CRM",
        "Super Admin CRM with secure login",
        "Team-member logins with role-based access",
        "Super admin assigns leads to any team member",
        "Leads board - search, filters, statuses & stat cards",
        "Customers, Payday customers & KYC management",
        "WhatsApp, click-to-call & responsive design",
        "SEO-friendly build, SSL & technical setup",
    ],
    "not_covered": [
        "Domain & hosting - arranged by the client (dynamic app + database)",
        "Payment gateway & its transaction fees (if added later)",
        "SMS / email / call-masking / telephony service subscriptions",
        "Legal / service content & copywriting (provided by the client)",
        "Mobile app (Android / iOS) - separate service",
        "Ongoing SEO, ads or content retainers (separate service)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-091",
        "package": "Website + Super Admin CRM + Team Login",
        "title": "Debt Counsellor Website + CRM",
        "subtitle": "Lead-generating website (counselbridge.in style) with a Super Admin CRM, team logins & lead assignment",
        "price": 18000,
        "price_note": "one-time (design & development)",
        "timeline": "25-35 working days",
        "summary": (
            "A complete solution for a debt-counselling / borrower legal-"
            "consultancy business: a professional public website that "
            "generates enquiries, built in the style of counselbridge.in, "
            "plus a Super Admin CRM with team-member logins to work those "
            "enquiries into clients. The website explains what you help with "
            "- EMI problems, credit-card dues, recovery-agent harassment, "
            "loan settlement / OTS and more - sets out borrowers' rights, "
            "walks visitors through your process, answers common questions "
            "and invites them to request a callback. Every enquiry flows "
            "straight into the CRM as a lead. In the CRM, the super admin "
            "sees all leads on one board with search, status filters and "
            "live stat cards, and assigns each lead to any team member; "
            "team members log in to their own portal, work only the leads "
            "assigned to them (or pick up unassigned ones), update status "
            "through the pipeline and add notes. Leads that convert become "
            "customers, with dedicated customer and KYC management. The "
            "whole system is responsive, SEO-friendly and secured with SSL."
        ),
        "sections": [
            {
                "heading": "Public website (lead generation)",
                "items": [
                    "Home - strong value proposition, trust signals "
                    "(lawyer-handled, confidential, RBI fair-practice) & "
                    "clear call-to-action",
                    "\u201cWhat's happening to you?\u201d section - common borrower "
                    "situations with rights & how you help",
                    "Services - personal loan EMIs, credit-card dues, "
                    "recovery-agent harassment, loan settlement / OTS, loan-"
                    "app harassment, business-loan defaults",
                    "How it works - settlement / resolution process shown as "
                    "clear steps",
                    "About + borrower-rights information section",
                    "FAQ section with common loan / recovery questions",
                    "Compliance / safety notice banner (official-payment "
                    "warning)",
                    "Contact / Request-a-callback with enquiry forms",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Lead capture & conversion",
                "items": [
                    "Request-a-callback & enquiry forms capturing name, "
                    "phone, city, need & outstanding amount",
                    "Every submission created as a lead in the CRM "
                    "automatically",
                    "WhatsApp click-to-chat & click-to-call buttons",
                    "Auto lead ID per enquiry (e.g. CBR-0059 style)",
                    "Email / notification on new lead (where a free "
                    "service is available)",
                ],
            },
            {
                "heading": "Super Admin CRM - lead management",
                "items": [
                    "Secure Super Admin (manager) portal login",
                    "Leads board with columns - received, name & lead ID, "
                    "phone, needs help with, outstanding, city, status, "
                    "assigned-to",
                    "Live stat cards - unassigned, my open leads, open "
                    "leads, new today",
                    "Status pipeline - new, contacted, interested, "
                    "onboarded, not interested, closed, decommissioned",
                    "Filter leads by status (open / unassigned / mine / all "
                    "/ etc.) and search by name, phone, email or city",
                    "Super admin assigns (or re-assigns) any lead to any "
                    "team member",
                    "Per-lead notes, activity history & report / flag action",
                    "Export leads to CSV / Excel",
                ],
            },
            {
                "heading": "Team member portal & roles",
                "items": [
                    "Individual team-member logins with role-based access",
                    "Team member sees leads assigned to them + can pick up "
                    "unassigned leads (\u201cAssign to me\u201d)",
                    "Update lead status, add notes & log follow-ups",
                    "Restricted visibility - team members see only what their "
                    "role permits; super admin sees everything",
                    "Admin manages team members - add, edit, deactivate",
                ],
            },
            {
                "heading": "Customers & KYC management",
                "items": [
                    "Convert a lead into a customer on onboarding",
                    "Customers and Payday-customers sections",
                    "New customer / new payday-customer capture",
                    "KYC and Payday-KYC records management",
                    "Link each customer back to the originating lead & "
                    "assigned advisor",
                ],
            },
            {
                "heading": "SEO, security, hosting & delivery",
                "items": [
                    "SEO-friendly build - titles, meta, clean URLs, sitemap "
                    "& schema",
                    "SSL (HTTPS) configuration",
                    "Fast-loading, mobile-first build tested across browsers "
                    "& devices",
                    "Deployment to your hosting (dynamic app + database) with "
                    "help connecting your domain",
                    "Secure login, hashed passwords & basic access controls",
                    "A guided walkthrough & handover for the super admin and "
                    "team",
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
        "Domain and hosting are arranged and paid for by the client; as this includes a dynamic CRM with logins and a database, hosting must support a server-side application and database (a static free tier is not sufficient). We will advise on a suitable plan and help deploy.",
        "This package covers the website and the CRM features listed (lead assignment, statuses, team logins, customers & KYC); a payment gateway, call-masking / telephony, SMS / email services and a mobile app are not included and can be quoted separately.",
        "All website, service and legal content and images are provided by the client; the client is responsible for the accuracy and regulatory compliance of all content.",
        "Secure login and basic access controls are included; a formal security audit / penetration test is a separate service.",
        "Timelines begin once the content, logo, hosting access and advance payment are received.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
