"""
Bhama Vision - clothing brand e-commerce store quotation content.

A polished single-brand clothing / apparel online store with up to 30
product listings, clothing-specific features (size & colour variants,
size chart, collections, wishlist), cart, checkout, payment gateway and a
full admin panel. Free-plan hosting is included; the domain is arranged by
the client. Comes with 1 year of bug & error support. Reuses the Bhama
Vision quotation renderer:

    python3 build_clothing_ecommerce_quote.py

Edit price, features, client or terms below, then re-run.
"""

# Product listings covered by this package. Repeated in the included list,
# the bullets and the terms so the fixed price is unambiguous.
MAX_PRODUCTS = 30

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
    "note": "Clothing brand e-commerce store (30 listings) with admin panel",
}

# Requirements box shown on the quotation (two columns).
REQUIREMENTS = {
    "title": "What's included & what's not",
    "left_label": "Included in this package",
    "right_label": "Not included",
    "covered": [
        "Polished, responsive clothing / apparel online store",
        "Up to {} product listings set up with photos & details".format(
            MAX_PRODUCTS),
        "Size & colour variants with per-variant stock",
        "Size chart & care / fabric details on each product",
        "Collections (new arrivals, men / women, sale) & wishlist",
        "Cart, checkout, order placement & order tracking",
        "Payment gateway integration (UPI / cards / net banking) + COD",
        "Full admin panel to manage products, orders & customers",
        "SEO-friendly build (titles, meta, clean URLs, sitemap)",
        "Hosting - free plan; 1 year bug & error support",
    ],
    "not_covered": [
        "Domain - arranged and paid by the client (not on our side)",
        "Payment gateway account & its transaction fees",
        "Product photos, model shots & copy (provided by the client)",
        "Products beyond {} (added at a small per-product charge)".format(
            MAX_PRODUCTS),
        "SMS / email / OTP sending service subscription",
        "Product photography & content writing",
        "SEO campaigns & paid ads (separate service)",
    ],
}

# ---------------------------------------------------------------------------
# The quotation(s).
# ---------------------------------------------------------------------------
QUOTATIONS = [
    {
        "id": "BV-Q-2026-073",
        "package": "Clothing Store + Admin Panel",
        "title": "Clothing Brand E-Commerce Store",
        "subtitle": "Single-brand apparel store with size/colour variants & admin panel",
        "price": 6000,
        "price_note": "one-time (design & development)",
        "timeline": "12-18 working days",
        "summary": (
            "A polished online store for your clothing brand, built the way "
            "fashion shoppers expect. Products are presented with a strong "
            "home page, clean collection pages (new arrivals, men / women, "
            "sale) and product pages with an image gallery, "
            "size and colour selection, a size chart and fabric / care "
            "details. Shoppers add to cart or save pieces to a wishlist, "
            "then check out paying securely by UPI, card or net banking, or "
            "with Cash on Delivery, and can track their order. Up to "
            + str(MAX_PRODUCTS) + " products are set up for you, each with "
            "its sizes and colours. Running it all is a full admin panel for "
            "products, variants, stock, prices and offers, orders with their "
            "payment status, and customers. The store is built SEO-friendly "
            "so it can be found on Google, and comes with a free hosting "
            "plan and 1 year of bug & error support. The domain is arranged "
            "by you, and we will help connect it."
        ),
        "sections": [
            {
                "heading": "Storefront (customer-facing)",
                "items": [
                    "Brand home page with hero banners, new arrivals, "
                    "featured collections & call-to-action",
                    "Collection / category pages - new arrivals, men, women, "
                    "sale and more - with filters (size, colour, price) & "
                    "sort",
                    "Product detail page with image gallery, size & colour "
                    "selection, price, MRP & savings",
                    "Size chart and fabric / care details on each product",
                    "Up to {} products set up with photos, sizes, colours & "
                    "details".format(MAX_PRODUCTS),
                    "Out-of-stock sizes / colours clearly marked",
                    "Add to cart, wishlist / save for later, and a smooth "
                    "checkout",
                    "Coupon / discount code entry at checkout",
                    "Order confirmation and order tracking for the customer",
                    "Content pages: about, contact and policy pages "
                    "(shipping, returns / exchange, privacy)",
                    "Fully responsive - built mobile-first for phone "
                    "shoppers",
                ],
            },
            {
                "heading": "Payments & checkout",
                "items": [
                    "Payment gateway integration (Razorpay / PayU / "
                    "Instamojo - your choice)",
                    "Accept UPI, debit & credit cards, net banking and "
                    "wallets",
                    "Cash on Delivery option you can switch on or off",
                    "Secure, PCI-compliant hosted checkout - card details "
                    "never touch your website",
                    "Automatic payment success / failure handling with the "
                    "order status updated accordingly",
                    "Order confirmation on screen and by email",
                ],
            },
            {
                "heading": "Admin panel",
                "items": [
                    "Secure admin login with a dashboard of orders, sales & "
                    "low-stock items",
                    "Products - add, edit, remove; set price, MRP, photos & "
                    "status",
                    "Size & colour variants with per-variant stock & SKU",
                    "Collections / categories - create, rename & reorder",
                    "Order management - view every order, its items & payment "
                    "status; update status through to delivered",
                    "Customers list with order history",
                    "Coupons & offers - percentage or flat discount, minimum "
                    "order, validity & usage limits",
                    "Homepage banner & featured-product management",
                    "Basic sales reports, exportable to Excel",
                    "A guided walkthrough & handover so your team can run the "
                    "store",
                ],
            },
            {
                "heading": "SEO, design & delivery",
                "items": [
                    "SEO-friendly build - titles, meta descriptions, clean "
                    "URLs, headings, image alt text & XML sitemap",
                    "Product structured data so listings can show rich "
                    "results on Google",
                    "Brand-matched design using your colours, logo & fonts",
                    "Fast-loading, mobile-first storefront",
                    "WhatsApp click-to-chat button for quick enquiries",
                    "Testing across major browsers & devices before launch",
                    "Hosting on a free plan, with help connecting your "
                    "domain",
                    "1 year of support for bugs & errors after launch",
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
    "payment": "40% advance to start, 30% at midway, 30% on delivery (or as mutually agreed).",
    "notes": [
        "All prices are in Indian Rupees (INR) and are one-time for the work quoted.",
        "The domain is not on our side - it is arranged and paid for by the client directly; hosting is included and we will help connect the domain.",
        "This package covers up to {} product listings (including their size & colour variants); additional products are added at a small per-product charge.".format(
            MAX_PRODUCTS),
        "The payment gateway account is opened in the client's name with the client's KYC; its transaction fees are charged by the gateway and are not part of this quote.",
        "Product photos, model shots, copy and the price list are provided by the client.",
        "Any SMS / email / OTP sending service subscription is arranged and paid for by the client.",
        "Timelines begin once the content, product list and advance payment are received.",
        "1 year support covers bugs & errors only (things that stop working). It does not cover content changes, new features or redesigns.",
        "Hosting is provided on a free plan; upgrading to paid hosting (for higher traffic or needs) is optional and charged separately.",
        "Prices are exclusive of GST, if applicable.",
    ],
}
