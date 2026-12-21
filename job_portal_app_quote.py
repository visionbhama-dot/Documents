"""
Bhama Vision - job portal mobile app (Indeed-style) quotation.

A cross-platform (Android + iOS) job portal app with a job-seeker side, an
employer side, a backend API and a super-admin web panel - jobs, search &
filters, resume upload, easy apply & application tracking, employer job
posting & applicant management, push notifications. All accounts and
third-party services (app-store accounts, hosting/server, domain, SMS/OTP,
push, maps, payment gateway, etc.) are arranged and paid for by the client.
Reuses the Bhama Vision quotation renderer:

    python3 build_job_portal_app_quote.py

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
    "note": "Job portal mobile app (Indeed-style) - Android + iOS, with admin panel",
}

REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Cross-platform mobile app - Android + iOS",
        "Job-seeker side - profile, resume, search, apply & tracking",
        "Employer side - company profile, post jobs & manage applicants",
        "Backend API + database (jobs, users, applications)",
        "Super-admin web panel - users, jobs, moderation & reports",
        "Powerful job search with filters & job alerts",
        "Push notifications (new jobs, application updates)",
        "Secure login (OTP / email / Google) & role-based access",
        "App store submission assistance (on client accounts)",
        "90 days post-launch bug & error support",
    ],
    "not_covered": [
        "All accounts & services - arranged and paid by the client (see "
        "below)",
        "Play Store & Apple App Store developer accounts",
        "Hosting / server, domain, SMS / OTP, push & maps API costs",
        "Payment gateway & its fees (if monetisation is added)",
        "App content, company / job data & images (client provides)",
        "Ongoing maintenance / AMC & new features (quoted separately)",
    ],
}

QUOTATIONS = [
    {
        "id": "BV-Q-2026-093",
        "package": "Job Portal App (Android + iOS) + Admin",
        "title": "Job Portal Mobile App",
        "subtitle": "Indeed-style job portal app - job seekers, employers, backend & admin panel (Android + iOS)",
        "price": 80000,
        "price_note": "one-time (design & development)",
        "timeline": "8-12 weeks",
        "summary": (
            "A complete, Indeed-style job portal mobile app for both Android "
            "and iOS, with a job-seeker side, an employer side, a backend "
            "API and a super-admin web panel to run the whole platform. Job "
            "seekers create a profile, upload a resume, search and filter "
            "jobs, apply in a few taps and track their applications, with "
            "push notifications and job alerts keeping them updated. "
            "Employers register, create a company profile, post and manage "
            "jobs, and review, shortlist and contact applicants. A "
            "super-admin web panel gives you control over users, jobs, "
            "categories, moderation and reports. The app is built "
            "cross-platform for a consistent look and faster delivery, with "
            "secure login, a scalable backend and a clean, modern design. "
            "All accounts and third-party services (app-store accounts, "
            "hosting / server, domain, SMS / OTP, push, maps and any payment "
            "gateway) are arranged and paid for by you, and the package "
            "includes help submitting to the stores on your accounts plus 90 "
            "days of post-launch bug & error support."
        ),
        "sections": [
            {
                "heading": "Platforms & architecture",
                "items": [
                    "Cross-platform app for Android & iOS (single codebase, "
                    "e.g. Flutter / React Native)",
                    "Backend API + database powering both apps and the admin "
                    "panel",
                    "Super-admin web panel (browser-based)",
                    "Secure authentication - OTP / email / Google sign-in",
                    "Scalable, documented structure for future growth",
                ],
            },
            {
                "heading": "Job-seeker side",
                "items": [
                    "Onboarding & login; profile with skills, experience & "
                    "location",
                    "Resume upload (and basic profile-to-resume)",
                    "Job search with filters - role, location, salary, job "
                    "type & experience",
                    "Job detail pages with company info; save / bookmark "
                    "jobs",
                    "Easy apply and application tracking (applied / viewed / "
                    "shortlisted / rejected)",
                    "Job alerts & push notifications for matching / new jobs",
                    "Recommended jobs based on profile & activity",
                ],
            },
            {
                "heading": "Employer side",
                "items": [
                    "Employer registration & company profile",
                    "Post jobs with description, location, salary, type & "
                    "skills",
                    "Manage job listings - edit, pause, close & repost",
                    "View applicants, shortlist, reject & download resumes",
                    "Contact / notify candidates on status changes",
                    "Employer dashboard - active jobs & applicant counts",
                ],
            },
            {
                "heading": "Super-admin web panel",
                "items": [
                    "Secure admin login with dashboard & key metrics",
                    "Manage job seekers & employers (approve, block, verify)",
                    "Manage & moderate job postings (approval queue)",
                    "Manage categories, skills, locations & master data",
                    "Reports & basic analytics (users, jobs, applications)",
                    "Content / banner management & push broadcast",
                ],
            },
            {
                "heading": "Backend, notifications & integrations",
                "items": [
                    "REST API, database design & secure data handling",
                    "Push notifications (e.g. Firebase Cloud Messaging)",
                    "Search & filtering optimised for large job volumes",
                    "Resume / file storage & handling",
                    "Email / SMS-OTP integration hooks (service by client)",
                    "Maps / location hooks for location-based search "
                    "(service by client)",
                ],
            },
            {
                "heading": "Design, QA, launch & support",
                "items": [
                    "Clean, modern UI/UX matched to your brand",
                    "Testing across major Android & iOS devices",
                    "Play Store & App Store submission assistance (on your "
                    "developer accounts)",
                    "Deployment of backend & admin panel to your hosting",
                    "Source code handover & a guided walkthrough",
                    "90 days of post-launch bug & error support",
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
    "payment": "30% advance, 30% on backend & core apps, 20% at beta / UAT, 20% on final delivery & store submission (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the design & development work quoted.",
        "All accounts and third-party services are arranged and paid for by the client, including: Google Play Store and Apple App Store developer accounts, hosting / server, domain, SMS / OTP gateway, push-notification service, maps / location API and any payment gateway (and their usage fees).",
        "iOS build, testing and App Store submission require an active Apple Developer account (and Apple's tooling) provided by the client.",
        "This quotation covers the features listed; monetisation (paid job posts / subscriptions / in-app payments), chat/messaging, video and advanced AI matching are not included and can be quoted separately.",
        "App content, company and job data, logo and images are provided by the client; the client is responsible for the accuracy and compliance of all content and user data (including applicable data-protection requirements).",
        "90 days of post-launch support covers bugs and errors only (things that stop working); new features, content changes and OS-version upgrades are quoted separately. Ongoing maintenance / AMC can be arranged separately.",
        "Timelines begin once the content, brand assets, accounts/service access and advance payment are received, and depend on timely client feedback and store review times.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
