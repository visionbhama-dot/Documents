"""
Bhama Vision - Shopify e-commerce website (20 products) quotation content.

A Shopify online store setup & design for a single seller with up to 20
product listings, payment gateway integration and the built-in Shopify
admin to manage products, orders and customers. The Shopify subscription
plan is chosen, arranged and paid by the client (not on our side); hosting
is part of that Shopify plan, so there is no separate hosting from us. The
domain is arranged by the client (not included). Reuses the Bhama Vision
quotation renderer:

    python3 build_shopify_ecommerce_quote.py

Edit price, features, client or terms below, then re-run.
"""

# Scope cap - repeated in the included list, the bullets and the terms so
# the fixed price is unambiguous. Adjust if the client needs more.
MAX_PRODUCTS = 20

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

# Client the quotation is prepared for.
CLIENT = {
    "name": "Prospective Client",
    "company": "Confidential",
    "note": "Shopify e-commerce website (20 products) with payment integration & store admin",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Shopify store setup & professional theme customization",
        "Up to {} product listings set up with photos, price & details".format(MAX_PRODUCTS),
        "Payment gateway integration (UPI / cards / net-banking / wallets)",
        "Cart, secure checkout & Cash on Delivery",
        "Shopify admin set up to manage products, orders & customers",
        "Collections, navigation menus & key content pages",
        "WhatsApp integration (click-to-chat button)",
        "Basic on-page setup - titles, meta & clean URLs",
    ],
    "not_covered": [
        "Shopify subscription plan - chosen, arranged and paid by the client",
        "Domain - arranged and paid by the client (not included)",
        "Payment gateway account & its transaction fees",
        "Product photos & content (provided by the client)",
        "Products beyond {} (added at a small per-product charge)".format(MAX_PRODUCTS),
        "Paid Shopify apps / themes & SMS / email / OTP subscriptions",
        "SEO / marketing campaigns (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-082",
        "package": "Shopify Store + Payment Integration",
        "title": "Shopify E-Commerce Website (20 Products)",
        "subtitle": "Shopify store setup & design with payment integration & store admin (Shopify plan & domain not included)",
        "price": 8500,
        "price_note": "one-time (store setup, design & development)",
        "timeline": "10-14 working days",
        "summary": (
            "A complete, ready-to-launch Shopify online store for a single "
            "seller with up to {} product listings, set up and designed on "
            "your own Shopify account. Customers browse your products with "
            "image galleries, add items to the cart and check out securely "
            "with an integrated payment gateway (UPI / cards / net-banking / "
            "wallets) or Cash on Delivery, while you manage products, orders "
            "and customers from the built-in Shopify admin. There is a "
            "WhatsApp chat button for quick enquiries. The Shopify "
            "subscription plan is chosen, arranged and paid by you directly "
            "with Shopify (it is not on our side), and hosting is part of "
            "that plan - so there is no separate hosting from us. The domain "
            "is arranged by you (not included), and we will help connect it "
            "to the store.".format(MAX_PRODUCTS)
        ),
        "sections": [
            {
                "heading": "Store setup & design",
                "items": [
                    "Set up and configure your Shopify store on your own "
                    "Shopify account",
                    "Professional theme selection and customization to your "
                    "brand colours & logo",
                    "Home page with banners, featured products & collections",
                    "Collections / categories, navigation menus & search",
                    "Product detail pages with image gallery, variants & "
                    "price",
                    "Up to {} product listings set up with photos, price and "
                    "details".format(MAX_PRODUCTS),
                    "Content pages: about, contact and policy pages",
                    "WhatsApp click-to-chat button for quick enquiries",
                    "Fully responsive across mobile, tablet & desktop",
                ],
            },
            {
                "heading": "Payment gateway integration",
                "items": [
                    "Integration of a leading Indian payment gateway "
                    "(Shopify Payments / Razorpay / PayU / Cashfree or "
                    "similar)",
                    "Accept UPI, credit / debit cards, net-banking & wallets",
                    "Secure checkout with order confirmation",
                    "Cash on Delivery as an additional option",
                ],
            },
            {
                "heading": "Shopify admin",
                "items": [
                    "Shopify admin set up for the store owner",
                    "Add, edit and remove products, collections & variants",
                    "Upload product photos and set price, stock and status",
                    "Order management - view orders and update fulfilment "
                    "status",
                    "Customer list and enquiries in the Shopify admin",
                    "Shipping, taxes and basic store settings configured",
                    "A short walkthrough so you are comfortable running the "
                    "store",
                ],
            },
            {
                "heading": "Design & delivery",
                "items": [
                    "Design matched to your brand colours and logo",
                    "Basic on-page SEO - titles, meta descriptions & clean "
                    "URLs",
                    "Fast-loading, mobile-first storefront",
                    "Testing across major browsers and devices before launch",
                    "Help connecting the domain you have arranged to the "
                    "Shopify store",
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

# Terms shown on the closing page of the quotation.
TERMS = {
    "validity_days": 15,
    "payment": "50% advance to start, 50% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the store setup, design & development work quoted.",
        "The Shopify subscription plan is chosen, arranged and paid by the client directly with Shopify; it is not included in this quotation. Hosting is part of the Shopify plan, so there is no separate hosting charge from us.",
        "The domain is NOT included; it is arranged and paid for by the client directly. We will help connect it to the store.",
        "This package covers up to {} product listings; additional products are added at a small per-product charge.".format(MAX_PRODUCTS),
        "The payment gateway account (and its transaction fees), paid Shopify apps / themes and any SMS / email / OTP service are arranged and paid for by the client directly.",
        "Product photos and content are provided by the client.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
