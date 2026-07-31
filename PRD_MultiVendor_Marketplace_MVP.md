# Product Requirements Document (PRD)
## Multi-Vendor E-commerce Marketplace — MVP

**Project type:** University Software Design (SD) Assignment
**Reference inputs:** `SD_Project_Requirements_Original.pdf` + `After.noon` Figma bento wireframe (UI style reference only)

---

## 1. Overview

A multi-vendor e-commerce marketplace (Daraz/Amazon-style) with three user roles: **Customer**, **Vendor**, and **Admin**. Customers buy from multiple independent vendors in one unified cart/checkout. Vendors manage their own storefront, inventory, and earnings. Admin oversees the whole ecosystem, verifies vendors, and takes an automated commission on every sale.

**Important note on the Figma file:** The provided Figma/wireframe (`After.noon Store`) is a **generic single-vendor storefront homepage template** (hero banner, categories, bestsellers, featured products, sale section, newsletter, reviews, footer). It only gives **visual style/layout direction for the Customer-facing homepage** — it does **not** contain screens for login, cart, checkout, vendor storefront, vendor dashboard, or admin dashboard. Those need to be designed fresh, using the same visual language (rounded bento-style cards, minimal black/white/grey palette, generous whitespace).

---

## 2. User Roles

| Role | Core Need |
|---|---|
| Customer | Browse multi-vendor products, unified cart, checkout, track orders, review sellers |
| Vendor | Manage own storefront/products/orders without seeing admin controls |
| Admin | Approve vendors, oversee global sales, resolve disputes, control commission |

---

## 3. Confirmed Decisions

These were open questions in the first draft — now confirmed:

1. **Tech stack (confirmed):**
   - **Frontend:** React.js + Vite + Tailwind CSS + React Router + Framer Motion (animations), fully responsive for Mobile, Tablet & Desktop.
   - **Backend:** Django + Django REST Framework, **PostgreSQL** database. Frontend and backend are **decoupled** — Django serves a REST API only (no Django templates), React SPA consumes it. Auth via JWT (`djangorestframework-simplejwt`), CORS enabled via `django-cors-headers`.
2. **Payment (confirmed):** **aamarPay Sandbox** — a real Bangladeshi payment gateway in test mode. Direct bKash merchant integration was rejected as infeasible for a student project, but aamarPay's sandbox needs **no account, no signup and no approval wait**: the test credentials are published openly in their docs. See §8.1 for the full flow.

   **Why this beats the alternatives:** the original brief asked for "a payment system API like bKash for demo payment" — aamarPay is an *aggregator* that fronts bKash, Nagad, Rocket, cards and wallets behind one API, so it satisfies the brief more completely than bKash alone would. It's also a genuine third-party gateway integration rather than a simulated one, which is a materially stronger thing to defend in a viva.

   Email is still used, but for **order confirmation notifications** only — not as the payment mechanism.
3. **Admin scope (confirmed):** Admin **only verifies vendor accounts** at registration (approve/reject) — no per-product approval needed. Admin can also **ban/suspend a problematic vendor or customer account** at any time (e.g. for fraud, bad behavior, repeated disputes).
4. Single currency (BDT), single country/region for shipping — no multi-currency.
5. Payout to vendors is simulated (a "Request Payout" button + admin marks as paid) — no real bank transfer integration for MVP.

---

## 4. Functional Requirements

### 4.1 Customer (Marketplace Frontend)
- Signup/Login (email + password; OTP optional/stretch goal)
- Homepage — styled per Figma reference (hero, categories, bestsellers, featured, sale, newsletter, footer)
- Product listing page with search + category filter
- Product detail page showing: price, images, vendor name/badge, return policy, shipping time, ratings
- Vendor Storefront / Seller Profile page — vendor's ratings, reviews, all their products
- Unified Cart — items from multiple vendors, single checkout
- Checkout — address, order summary, then redirect to the **aamarPay hosted payment page**; return to an order-confirmation screen on success/failure/cancel
- Order History / Order Tracking (status: placed → shipped → delivered)
- Review & Rating — per product and per vendor

### 4.2 Vendor (Vendor Dashboard)
- Vendor Registration form (business name, details) → pending admin approval
- Login (separate vendor auth, same system different role)
- Dashboard home: sales summary, recent orders
- Product management: add/edit/delete product, stock, price, images
- Order management: view orders containing their products, update shipping status
- Shipping configuration: set own shipping rate/method
- Earnings page: gross sales, platform commission deducted, net earnings, payout request

### 4.3 Admin (Marketplace Backend)
- Admin login (fixed/seeded account for MVP)
- Vendor verification queue: approve/reject new vendor applications
- **Account management: ban/suspend a vendor or customer account** (e.g. fraud, repeated disputes, bad behavior) — banned vendors' products stop showing publicly, banned users can't log in
- Global sales dashboard: total orders, total revenue, top vendors
- Commission settings: set commission % (auto-applied on every order split)
- Dispute list: view flagged orders/reviews, mark resolved
- Manage payout requests from vendors (mark as paid)

### 4.4 Cross-cutting
- **Automated Commission Split:** on each paid order, system calculates `vendor_earning = amount - (amount * commission%)` and logs both sides — no manual math.
- **Review & Rating System:** buyers rate both product and seller; average shown on storefront/product page.
- **Payment:** aamarPay Sandbox hosted checkout. Order is only marked paid after **server-side verification** against aamarPay's Search Transaction API — never from the browser redirect alone.

---

## 5. Non-Functional Requirements

- Responsive (mobile + desktop) — Figma reference is desktop-first, but marketplace traffic is majority mobile, so this matters.
- Role-based access control (Customer/Vendor/Admin) via auth middleware (JWT recommended).
- Basic input validation & error handling on all forms.
- Reasonably clean, demoable UI matching the bento/minimal aesthetic of the reference.

---

## 6. Gaps Found in the Original Requirements Doc (and recommendations)

These were either missing, vague, or only partially specified in the original PDF. Status after your answers:

**✅ Resolved (your decisions):**
1. **Frontend tech stack** → React.js + Vite + Tailwind CSS + React Router + Framer Motion, responsive on mobile/tablet/desktop.
2. **Backend tech stack** → Django + Django REST Framework + PostgreSQL, decoupled REST API architecture.
3. **Product approval process** → Admin verifies **vendor accounts only**, not individual products. Admin can also **ban/suspend** a problematic vendor or customer.
4. **Payment** → **aamarPay Sandbox** (real gateway, test mode, open credentials). Replaces both the rejected bKash merchant integration and the earlier email-OTP mock.

**⚠️ Still open (defaults assumed below, flag if you want changes):**
5. ~~**No UI wireframes for vendor dashboard, admin dashboard, cart, checkout, login/register, or seller profile**~~ → **now resolved.** All 22 missing screens are mocked up in `Marketplace_Screen_Mockups.html`, using the same design tokens as the Figma reference.
6. **Order tracking/order history** for customers isn't mentioned in the original doc, but is essential — added above.
7. **Search & filtering** on the marketplace isn't mentioned — needed for a multi-vendor catalog to be usable.
8. **Dispute resolution workflow** is mentioned ("handle site-wide disputes") but with no detail on *how*. *Recommendation for MVP: a simple "flagged orders" list admin can mark resolved.*
9. **Payout method/schedule** for vendors not specified. *Recommendation: on-demand "Request Payout" simulated for MVP.*
10. **Refund/return process** not detailed even though "return policy" is displayed to customers — for MVP this can just be a policy **text field**, not an actual automated refund flow.
11. **Product variants** (size/color) not mentioned — fine to skip for MVP, flag as future scope.

None of these block starting the build — they're handled with sensible MVP-scope defaults — but worth mentioning to your supervisor so they know it was a deliberate scoping decision, not an oversight.

---

## 7. MVP Scope (In vs. Out)

**In scope (build this):**
- 3 roles, auth, vendor verification queue, product CRUD, unified cart & checkout, aamarPay Sandbox payment with server-side verification, order status tracking, review/rating, commission split logic, basic admin & vendor dashboards.

**Out of scope for MVP (mention as "future work" in your report):**
- Real payment settlement / real payouts
- Product variants, multi-currency, multi-language
- Advanced analytics/BI dashboards
- Real-time chat/notifications
- Automated refund processing

---

## 8. Confirmed Tech Stack

| Layer | Choice |
|---|---|
| Frontend | React.js + Vite + Tailwind CSS + React Router + Framer Motion |
| Backend | Django + Django REST Framework (API only, no templates) |
| Database | PostgreSQL |
| Auth | JWT via `djangorestframework-simplejwt` |
| CORS | `django-cors-headers` |
| Images | Django `ImageField` + Pillow (local media storage for MVP) |
| Payment | **aamarPay Sandbox** — hosted checkout + server-side transaction verification |
| Email | Django `django.core.mail` + Gmail SMTP — order confirmations only |
| Tunnelling (dev) | ngrok or cloudflared — required so aamarPay can reach your local callback URLs |
| Hosting (demo) | Netlify/Vercel (frontend) + Render/Railway (Django + Postgres) |

**Key Python packages:** `django`, `djangorestframework`, `djangorestframework-simplejwt`, `django-cors-headers`, `psycopg2-binary`, `pillow`, `python-decouple` (env vars), `django-filter` (search/filter), `requests` (aamarPay API calls).

### 8.0 Design Tokens

Palette (four tones), already applied throughout `Marketplace_Screen_Mockups.html`:

| Hex | Name | Used for |
|---|---|---|
| `#0B0909` | Ink | Body text, dark bands, primary borders |
| `#2E4540` | Pine | Dashboard sidebars, feature tiles, dark metric cards |
| `#408175` | Teal | Primary buttons, active states, success, sales data |
| `#B5B9F0` | Periwinkle | Hero surfaces, highlights, commission data series |

Supporting neutrals are tinted toward the periwinkle rather than pure grey, so nothing on the page
reads as an unstyled default: `#F4F5FA` (surface), `#E4E6F3` / `#D2D6EC` (placeholders),
`#E5E6EE` (hairlines), `#83868F` (secondary text).

Two off-palette status colours are deliberate: `#8A6A22` (warning) and `#9E4343` (danger). The
palette contains no warm tone, and "payment failed" or "account banned" cannot be signalled in
teal. Both are desaturated to sit alongside the core four.

**Tailwind config:** register these as `ink`, `pine`, `teal`, `peri` so component code reads
`bg-teal` / `text-ink` rather than raw hex values scattered through the JSX.

### 8.1 aamarPay Sandbox — Integration Detail

**Credentials (published openly by aamarPay — no signup needed):**

| | |
|---|---|
| Base URL | `https://sandbox.aamarpay.com` |
| Store ID | `aamarpaytest` |
| Signature Key | `dbb74894e82415a2f7ff0ec3a97e4183` |
| Initiate endpoint | `POST https://sandbox.aamarpay.com/jsonpost.php` |
| Verify endpoint | `GET https://sandbox.aamarpay.com/api/v1/trxcheck/request.php` |

Live credentials require contacting aamarPay support — **not needed and not wanted** for this project.

**Payment flow:**

```
1. Customer clicks "Pay" on checkout
2. Django POSTs to jsonpost.php with:
     store_id, signature_key, tran_id (your unique ID), amount, currency=BDT,
     cus_name, cus_email, cus_phone, cus_add1, cus_city, cus_country,
     success_url, fail_url, cancel_url, desc, type="json"
3. aamarPay responds with a payment_url
4. Browser is redirected to that URL -> aamarPay's hosted page
   (customer picks bKash / Nagad / card / wallet)
5. aamarPay redirects the browser back to success_url / fail_url / cancel_url
   AND separately fires an IPN webhook to your server
6. *** Django calls the Verify endpoint with request_id = your tran_id ***
7. Only if status_code == "2" AND amount matches the order total
   -> order.payment_status = "paid", commission split is written, stock decremented
```

**Step 6 is the one that matters.** aamarPay's own docs tell you to check the `status_code`
and `amount` fields. Never mark an order paid because the browser landed on your success URL —
a user can type that URL directly. Verify server-to-server, compare the amount, and only then
commit. This is the single best security point you can make in your report.

**Four gotchas that will cost you an evening each if you don't plan for them:**

1. **Decoupled frontend problem.** aamarPay redirects the *browser* and POSTs form data to
   `success_url`. That URL must point at a **Django** endpoint, not your React route. Django
   verifies the transaction, updates the order, then issues a `302` to the React app
   (`/orders/{id}?status=paid`). Getting this backwards is the most common integration bug.
2. **Localhost is unreachable.** aamarPay's servers can't call `http://localhost:8000`. Run
   `ngrok http 8000` (or a cloudflared tunnel) during development and use the public URL for
   `success_url`, `fail_url`, `cancel_url` and the IPN endpoint.
3. **`tran_id` must be unique per attempt.** If a payment fails and the customer retries, generate
   a fresh `tran_id` — reusing one causes aamarPay to reject or mis-associate the transaction.
   Store it on a `PaymentTransaction` row, not on `Order` directly.
4. **Double-processing.** The success redirect and the IPN webhook can both arrive. Wrap the
   "mark paid" logic in a DB transaction with a guard so it only ever runs once per order
   (`if order.payment_status != "pending": return`).

**What aamarPay does *not* do — important for a multi-vendor marketplace:** it does not split
payments between vendors. The full amount lands in the platform's single merchant account, and
the vendor/commission split stays **internal** — computed and stored on `OrderItem`, paid out
later via the payout flow. That is exactly how the PRD already models it, and it's how most real
marketplaces work. Note also that the gateway deducts its own processing fee (visible as
`processing_charge` / `rec_amount` in the verify response), which is separate from your platform
commission — worth a sentence in your report.

**Testing:** use small amounts (e.g. ৳10). Sandbox transactions are trials — no real money moves.

## 9. Data Models (Django / PostgreSQL)

Suggested app split: `accounts`, `vendors`, `catalog`, `orders`, `payments`, `reviews`.

| Model | Key fields |
|---|---|
| `User` (custom, extends `AbstractUser`) | `role` (customer/vendor/admin), `email` (unique, used as login), `phone`, `is_banned`, `ban_reason` |
| `VendorProfile` | `user` (OneToOne), `business_name`, `verification_status` (pending/approved/rejected), `shipping_rate`, `return_policy` (text), `badge_level`, `avg_rating` |
| `Category` | `name`, `slug` |
| `Product` | `vendor` (FK), `category` (FK), `name`, `description`, `price`, `stock`, `image`, `is_active` |
| `Cart` / `CartItem` | `user` (FK) / `cart`, `product`, `quantity` |
| `Order` | `customer` (FK), `total`, `shipping_address`, `status` (placed/shipped/delivered), `payment_status` (pending/paid/failed), `is_flagged` |
| `OrderItem` | `order`, `product`, `vendor`, `quantity`, `price`, `commission_amount`, `vendor_earning`, `shipping_status` |
| `PaymentTransaction` | `order` (FK), `tran_id` (unique), `gateway` (aamarpay), `amount`, `status` (initiated/success/failed/cancelled), `pg_txnid`, `payment_type`, `raw_response` (JSON), `verified_at` |
| `Review` | `customer`, `product` (nullable FK), `vendor` (nullable FK), `rating` (1–5), `comment` |
| `PayoutRequest` | `vendor`, `amount`, `status` (pending/paid), `requested_at`, `paid_at` |
| `PlatformSetting` | `commission_percentage` (singleton row, admin-editable) |

**Note on `User`:** create the custom user model **in the very first migration** — Django makes this painful to change later. Set `AUTH_USER_MODEL` in `settings.py` before the first `migrate`.

**Note on `PaymentTransaction`:** keep the gateway's full JSON response in `raw_response`. When a payment
mysteriously fails during your demo, that field is the only thing that will tell you why. A `gateway`
column also means swapping in a second provider later doesn't require a schema change.

---

## 10. Claude Code Prompt (copy-paste ready)

Use this in Claude Code to scaffold the MVP:

```
Before starting, tell me exactly what I need to have installed on my machine (Python
version, Node version, PostgreSQL) and confirm the commands you'll run to set them up,
before writing any code.

I'm building a university MVP: a multi-vendor e-commerce marketplace with three roles
(Customer, Vendor, Admin).

TECH STACK
- Backend: Django + Django REST Framework, PostgreSQL. API-only (no Django templates).
  JWT auth via djangorestframework-simplejwt. django-cors-headers for CORS.
  django-filter for search/filtering. Pillow + ImageField for product images.
- Frontend: React.js + Vite + Tailwind CSS + React Router + Framer Motion.
  Fully responsive for Mobile, Tablet & Desktop.
- Repo layout: /backend (Django project) and /frontend (Vite app) in one repo.

PAYMENT — read carefully
Use the aamarPay SANDBOX gateway (real Bangladeshi gateway, test mode, no account needed).

  Base URL:      https://sandbox.aamarpay.com
  Store ID:      aamarpaytest
  Signature Key: dbb74894e82415a2f7ff0ec3a97e4183
  Initiate:      POST https://sandbox.aamarpay.com/jsonpost.php
  Verify:        GET  https://sandbox.aamarpay.com/api/v1/trxcheck/request.php
                      ?request_id=<tran_id>&store_id=..&signature_key=..&type=json

  Put all of this in .env via python-decouple. Never hardcode credentials.

Flow to implement in backend/payments/:
 1. POST /api/payments/initiate/  -> creates a PaymentTransaction with a unique tran_id,
    POSTs to jsonpost.php with store_id, signature_key, tran_id, amount, currency=BDT,
    cus_name, cus_email, cus_phone, cus_add1, cus_city, cus_country, desc,
    success_url, fail_url, cancel_url, type="json". Returns the payment_url to React,
    which redirects the browser to it.
 2. success_url / fail_url / cancel_url must point at DJANGO endpoints, not React routes
    (aamarPay POSTs form data to them). Each one:
      a. calls the Verify endpoint with request_id = tran_id
      b. accepts the payment ONLY if status_code == "2" AND the returned amount equals
         the order total  <-- never trust the redirect alone, a user can forge that URL
      c. stores the full gateway JSON in PaymentTransaction.raw_response
      d. on success, inside ONE atomic transaction: set order.payment_status = "paid",
         compute commission_amount and vendor_earning per OrderItem, decrement stock
      e. then HTTP 302 the browser to the React app: /orders/{id}?status=paid|failed|cancelled
 3. Add an IPN webhook endpoint that runs the same verify-and-commit logic. Guard against
    double-processing: if order.payment_status != "pending", return early.
 4. If a payment fails and the customer retries, generate a NEW tran_id — never reuse one.

Local development: aamarPay cannot reach localhost, so the callback URLs must be public.
Read them from .env (e.g. PUBLIC_BASE_URL) so I can point them at an ngrok tunnel while
testing, and at the deployed domain later.

Note: aamarPay does NOT split payments between vendors. The full amount goes to the platform
merchant account; the vendor/commission split is internal bookkeeping on OrderItem, settled
later through the payout flow.

EMAIL is used only for notifications (order confirmation, vendor approval/rejection, payout
marked paid) via Django's send_mail(). Use the console email backend during development.

BUILD IN PHASES. After each phase, show me what was built and WAIT for me to say
"continue" before starting the next phase.

PHASE 1 — Project setup & auth
- Scaffold /backend Django project with apps: accounts, vendors, catalog, orders,
  payments, reviews. Configure PostgreSQL and python-decouple for env vars.
- IMPORTANT: create a custom User model extending AbstractUser with fields: role
  (customer/vendor/admin), unique email used as the login field, phone, is_banned,
  ban_reason. Set AUTH_USER_MODEL BEFORE running the first migration.
- Add VendorProfile model (OneToOne to User): business_name, verification_status
  (pending/approved/rejected), shipping_rate, return_policy, badge_level, avg_rating.
- DRF endpoints: register, login (JWT), refresh, me. Custom permission classes:
  IsCustomer, IsVendor, IsAdmin, IsApprovedVendor. Banned users must be rejected at login.
- Scaffold /frontend Vite + React + Tailwind + React Router. Auth context, token storage,
  protected routes per role, login and signup pages.
- Seed one admin account via a management command.

PHASE 2 — Vendor & Product management
- Vendor registration form -> creates VendorProfile with verification_status "pending".
- Admin: list pending vendors, approve/reject them.
- Admin: ban/unban any vendor or customer account with a reason. A banned vendor's
  products must stop appearing in public listings; banned users can't log in.
- Category and Product models. Vendor dashboard: add/edit/delete own products
  (name, description, price, stock, image upload, category, is_active).
- Public endpoints + pages: product listing with search and category filter
  (django-filter), and a product detail page showing vendor name, badge, return policy,
  shipping time and rating.

PHASE 3 — Storefront & Reviews
- Vendor storefront / seller profile page: vendor info, badge, avg rating, all their
  products, and their reviews.
- Review model + endpoints: a customer can review a product AND a vendor, but only
  after they have actually purchased from them (enforce this in the serializer).
- Recompute and cache VendorProfile.avg_rating when a review is saved.

PHASE 4 — Cart, Checkout & Orders
- Cart / CartItem models. Unified cart holding products from MULTIPLE vendors at once.
- Checkout: shipping address form + order summary grouped by vendor (each vendor's
  shipping_rate applied separately) + the aamarPay sandbox payment flow described above.
- On VERIFIED payment success, for each OrderItem compute:
    commission_amount = price * quantity * (commission_percentage / 100)
    vendor_earning    = price * quantity - commission_amount
  commission_percentage comes from a PlatformSetting singleton model, default 10%.
  Do this inside a database transaction and decrement product stock atomically.
- Customer order history page with status (placed/shipped/delivered).
- Vendor order page: see only OrderItems belonging to them, update shipping status.

PHASE 5 — Admin dashboard, Payouts & Disputes
- Admin dashboard: total sales, total commission earned, order count, top vendors,
  vendor list. Editable commission_percentage.
- Vendor earnings page: gross sales, commission deducted, net earnings, and a
  "Request Payout" button creating a PayoutRequest.
- Admin page to view PayoutRequests and mark them paid.
- Dispute handling: customer or vendor can flag an order (is_flagged + reason); admin
  sees a flagged-orders list and can mark each resolved.

DESIGN REFERENCE
I have a mockup file (Marketplace_Screen_Mockups.html) covering all 22 screens with the
exact design tokens as CSS variables at the top. Port those variables into the Tailwind
config first, then build each page to match its mockup.

DESIGN STYLE — set up the Tailwind theme FIRST, before building any component:
  ink:  #0B0909   body text, dark bands, primary borders
  pine: #2E4540   dashboard sidebars, feature tiles, dark metric cards
  teal: #408175   primary buttons, active nav, success states, sales data
  peri: #B5B9F0   hero surfaces, highlights, secondary data series
  surface #F4F5FA · placeholders #E4E6F3 / #D2D6EC · hairlines #E5E6EE
  secondary text #83868F · warning #8A6A22 · danger #9E4343
Never write raw hex in components — use the theme names.

Overall look: minimal and modern, generous whitespace, rounded bento-style cards
(radius ~16px), clean sans-serif typography, no heavy borders, subtle shadows only.
Primary buttons are teal with white text; ink is reserved for text and dark surfaces.
Use Framer Motion for smooth page and section transitions. Vendor/admin dashboards use
the same tokens with a denser, more functional layout.

Start with Phase 1.
```

---

## 11. Still Open

- Nothing blocking on payment. aamarPay sandbox credentials are public and already in §8.1.
- Nothing blocking. Optional next steps: ER diagram for the report, API endpoint spec, or start Phase 1 in Claude Code.
