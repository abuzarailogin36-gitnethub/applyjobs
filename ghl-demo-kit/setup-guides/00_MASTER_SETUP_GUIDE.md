# GHL Sub-Account Demo Kit — Master Setup Guide

**Agency:** _(new GHL account — fill in your white-label domain when configured)_
**Prepared:** 2026-07-24
**Delivery method:** manual CSV import (drag-drop into each sub-account)
**What's in this kit:** 300 realistic, DFW-localized sample leads (60 per vertical) formatted for GoHighLevel contact import, plus per-industry pipeline/tag/custom-field blueprints and a click-through demo for pitching local business owners.

> **Note:** These CSVs are account-agnostic — they import into ANY GHL account
> unchanged. The prior account was disconnected; no old-account IDs or domains
> are referenced anywhere in this kit.

---

## 1. The five verticals & their files

| # | Vertical | Import file | Leads | New sub-account name |
|---|----------|-------------|-------|----------------------|
| 1 | Auto Repair | `csv-imports/1_auto_repair_leads.csv` | 60 | _(create in new account)_ |
| 2 | Hair Salon | `csv-imports/2_hair_salon_leads.csv` | 60 | _(create in new account)_ |
| 3 | Nail Salon | `csv-imports/3_nail_salon_leads.csv` | 60 | _(create in new account)_ |
| 4 | Insurance Agency | `csv-imports/4_insurance_agency_leads.csv` | 60 | _(create in new account)_ |
| 5 | Real Estate / Land Wholesaling | `csv-imports/5_real_estate_land_leads.csv` | 60 | _(create in new account)_ |

> In your new GHL account, create a sub-account per vertical, then import the
> matching numbered CSV into each one (step 2 below).

---

## 2. How to import a CSV into a GHL sub-account (≈30 seconds each)

1. In the agency view, **switch into the sub-account** (or open its dashboard URL directly).
2. Left nav → **Contacts**.
3. Top-right → **`⋮` (more) → Import Contacts** (or the **Import** button).
4. Upload the matching CSV for that vertical.
5. **Map the columns.** GHL auto-maps the standard fields (First Name, Last Name, Email, Phone, Address, City, State, Postal Code, Tags, Source). For the industry-specific columns (e.g. *Vehicle Make*, *Est Annual Premium*, *Motivation*), either:
   - map them to **Custom Fields** you create in step 3 below, **or**
   - on the first import, choose **"Create new custom field"** right in the mapping screen — GHL will make them for you.
6. Confirm **Tags** and **Source** are mapped so segmentation works.
7. Click **Import**. Done — 60 contacts land in that sub-account.

**Tip:** Import into ONE sub-account at a time. The CSVs are numbered so you never mix them up.

---

## 3. Recommended custom fields per vertical

Create these once per sub-account (Settings → Custom Fields) so the extra columns have a home. Full lists are in each per-vertical guide, but at a glance:

- **Auto Repair:** Vehicle Year, Vehicle Make, Vehicle Model, License Plate State, Service Requested, Estimated Ticket, Preferred Contact
- **Hair Salon:** Preferred Stylist, Top Service, Avg Ticket, Visit Frequency, Last Visit
- **Nail Salon:** Preferred Tech, Favorite Service, Avg Ticket, Visit Frequency, Last Visit
- **Insurance:** Line of Business, Est Annual Premium, Preferred Carrier, Current Insurer, Renewal Month
- **Real Estate:** Property Address, County, Property Type, Motivation, Asking Price, Est ARV / Market, Max Offer (MAO), Exit Strategy

---

## 4. Pipelines (the "wow" of the demo)

Each CSV already has a **Pipeline Stage** column so contacts distribute across a realistic funnel. Build the matching pipeline in each sub-account (Settings → Pipelines → Add Pipeline), then the imported stages line up visually.

| Vertical | Pipeline name | Stages (in order) |
|----------|---------------|-------------------|
| Auto Repair | Service Pipeline | New Inquiry → Estimate Sent → Approved - Scheduled → In Service Bay → Ready for Pickup → Won - Paid → Lost / No-show |
| Hair Salon | Client Journey | New Lead → Consultation Booked → First Appointment → Regular Client → Rebooking Due → Win-Back → Lost |
| Nail Salon | Client Journey | New Lead → First Visit Booked → First-Time Client → Loyalty Member → Rebooking Due → Win-Back → Lost |
| Insurance | Quote-to-Bind | New Quote Request → Quoted → Follow-Up / Nurture → Application Sent → Bound - Won → Renewal Due → Lost |
| Real Estate | Acquisition Pipeline | New Lead → Contact Attempted → Appointment Set → Offer Made → Under Contract → Assigned / Closed - Won → Dead |

> **Manual step in GHL:** contact CSV import populates the *Pipeline Stage custom value*, but GHL does not auto-create Opportunity cards from a contact CSV. Two options:
> 1. **Fastest for a demo:** build the pipeline, then bulk-add contacts to it (Contacts → filter by tag → bulk action → "Add to pipeline / stage").
> 2. **Fully automated:** use a GHL Private Integration token + API and I'll script Opportunity creation directly (see section 6).

---

## 5. Tags & segmentation (already in the data)

Every lead carries 3–5 tags so you can demo automations live. Examples:
- Auto: `honda`, `oil-change`, `repeat`, `review-request`
- Insurance: `hot`, `bundle-opportunity`, `renewal-90d`, `realtor-referral`
- Real Estate: `hot`, `inherited`, `cash-buyer-ready`, `land`, `skip-traced`

Use these to demo: "Watch — I filter every *hot* + *renewal-90d* lead and fire a text blast in one click."

---

## 6. Optional: fully automated (API) path — for later

Current delivery method is **manual CSV import** (this guide). If you later want to
skip drag-drop, the same 300 leads + Opportunity cards can be pushed programmatically
with a **Private Integration token** (new account → Settings → Private Integrations,
scoped to Contacts + Opportunities). Note: this must be run from a machine that can
reach the GHL API — not from the Claude Code cloud container, which is network-blocked
from GHL.

---

## 7. Suggested onboarding order

1. In the **new GHL account**, create the first sub-account (e.g. Auto Repair) →
   import `1_auto_repair_leads.csv`, build the Service Pipeline, run the demo talk-track.
2. Repeat for Hair Salon, Nail Salon, Insurance, and Real Estate as you sign each client.
3. Use the **interactive demo** (`demo/`) in the actual sales meeting.
