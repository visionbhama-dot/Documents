# SaRa's Garment Exporter: WordPress theme "Bhama Vision V1"

A fully editable WordPress theme for **SaRa's Garment Exporter**, Shop No 280, Vardhman Plus Citi Mall, Dwarka Phase 1, Sector 23, Dwarka, New Delhi 110077 · 098109 80269.

![Homepage](bhama-vision-v1/screenshot.jpg)

## Install

1. Download [`bhama-vision-v1.zip`](bhama-vision-v1.zip) from this folder (or zip the `bhama-vision-v1/` folder yourself).
2. WordPress dashboard → **Appearance → Themes → Add New → Upload Theme** → choose the zip → **Activate**.
3. **Appearance → Bhama Vision Setup → Import demo content**. This adds 16 products, 6 collections, About/Contact/Blog pages, menus, 3 blog posts and 3 testimonials, using the bundled images.
4. **Settings → Permalinks** → "Post name" → Save.

## What you can edit (no code)

| What | Where |
|---|---|
| Hero slider (3 slides), highlights, about, collections, featured products, stats, why-us, process, gallery, testimonials, call-to-action, blog, contact | Appearance → Customize → **Bhama Vision Theme Options** (each section can be turned off; click the pencil icons in the preview) |
| Address, phone, WhatsApp, email, hours, Google map, social links | Customize → Business & Contact Details |
| Brand colours, top bar, header button, floating WhatsApp button | Customize → Header & Colours |
| Logo, favicon / inner-page banner | Customize → Site Identity / Header Image |
| **Products** (images, gallery, style code, fabric, sizes, colours, MOQ, price, lead time, featured flag) | Dashboard → **Products → Add Product** |
| Product categories with images | Products → Collections |
| Customer enquiries (saved + emailed) | Dashboard → **Enquiries** |
| Testimonials | Dashboard → Testimonials |
| Menus | Appearance → Menus |
| Page content | Pages (block editor). Templates: About Us, Contact Us, Full Width |

## Features

- Product catalogue at `/products/` with collection filters, product pages with an image gallery and lightbox, a specification table, WhatsApp enquiry and related products
- Enquiry / quote form on the homepage, product pages, contact page and a pop-up quote form on every page. Includes a honeypot and rate limiting, and every submission is stored in the dashboard. Shortcode: `[bv_enquiry_form]`
- LocalBusiness and Product schema (JSON-LD) and meta descriptions. Both switch off automatically when Yoast, Rank Math, AIOSEO or SEOPress is active
- Responsive layout (desktop, tablet, mobile) with a mobile slide-in menu, sticky header, scroll animations and support for reduced motion
- Block editor support (`theme.json` palette, wide/full alignment, editor styles), translation-ready (`bhama-vision` text domain)

## Before going live

- The stats figures (10+ years, 500+ designs, 20+ countries, 1000+ buyers) and the 3 testimonials are **sample content**. Replace them with real figures and real client reviews.
- Add the business email and opening hours in Customize → Business & Contact Details (left empty because they weren't provided). Until an email is set, enquiries go to the WordPress admin email.
- For reliable enquiry emails, install an SMTP plugin (e.g. WP Mail SMTP). Enquiries are saved in the dashboard either way.
- Demo images are royalty-free photos from Unsplash (see `bhama-vision-v1/assets/images/demo/CREDITS.txt`). Replace them with your own product photos for the best results.

Designed by Bhama Vision.
