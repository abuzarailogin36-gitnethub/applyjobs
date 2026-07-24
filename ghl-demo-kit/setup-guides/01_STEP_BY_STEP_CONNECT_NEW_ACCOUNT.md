# Step-by-Step: Load the Demo Kit into a NEW GHL Account

**Method:** manual (you drive the browser; drag-drop CSV import).
**Note:** button labels may differ slightly in your white-label version — the flow is the same.

---

## PART A — Log in
1. Open your **new** white-label agency login URL (not the old domain).
2. Log in as agency owner.
3. You land in the **Agency view** (account switcher near top-left).

## PART B — Create the 5 sub-accounts
Repeat once per vertical.
1. Left sidebar → **Sub-Accounts** (a.k.a. Accounts / Locations).
2. Top-right → **+ Create Sub-Account** → **blank** (skip snapshots).
3. Fill in Business Name, a DFW address (e.g. `Dallas, TX 75201`), Time Zone = **Central**, phone/email.
4. **Save.** Suggested names:
   - `Demo – Auto Repair`
   - `Demo – Hair Salon`
   - `Demo – Nail Salon`
   - `Demo – Insurance`
   - `Demo – Real Estate`

## PART C — Import leads (per sub-account)
Switch INTO the sub-account first.
1. Left sidebar → **Contacts**.
2. Top-right **⋮ / More** → **Import Contacts** (or **Import** button).
3. Upload the matching file:

   | Sub-account | File |
   |---|---|
   | Auto Repair | `1_auto_repair_leads.csv` |
   | Hair Salon  | `2_hair_salon_leads.csv` |
   | Nail Salon  | `3_nail_salon_leads.csv` |
   | Insurance   | `4_insurance_agency_leads.csv` |
   | Real Estate | `5_real_estate_land_leads.csv` |

4. **Map columns.** Standard fields auto-map (Name, Email, Phone, Address, City, State, Postal Code, Tags, Source).
5. Industry columns (Vehicle Make, Est Annual Premium, Motivation, etc.): choose **Create new custom field** → type **Text** (use **Number** for price/premium if desired).
6. Confirm **Tags** and **Source** are mapped (powers the automation demo).
7. Optional: **Add tag to all** → `demo-data` (lets you bulk-delete later).
8. **Import.** 60 contacts land. Repeat for all five.

## PART D — Build the pipeline (per sub-account)
1. **Settings → Pipelines** (or **Opportunities → Pipelines**).
2. **+ Create Pipeline**, add stages in order:

   | Vertical | Pipeline | Stages |
   |---|---|---|
   | Auto Repair | Service Pipeline | New Inquiry → Estimate Sent → Approved-Scheduled → In Service Bay → Ready for Pickup → Won-Paid → Lost/No-show |
   | Hair Salon | Client Journey | New Lead → Consultation Booked → First Appointment → Regular Client → Rebooking Due → Win-Back → Lost |
   | Nail Salon | Client Journey | New Lead → First Visit Booked → First-Time Client → Loyalty Member → Rebooking Due → Win-Back → Lost |
   | Insurance | Quote-to-Bind | New Quote Request → Quoted → Follow-Up/Nurture → Application Sent → Bound-Won → Renewal Due → Lost |
   | Real Estate | Acquisition | New Lead → Contact Attempted → Appointment Set → Offer Made → Under Contract → Assigned/Closed-Won → Dead |

3. **Save.**

## PART E — Populate the board
CSV import makes contacts, not opportunity cards. Add them in bulk:
1. **Contacts** → filter by a tag (e.g. `hot`) or select all.
2. **Bulk actions → Add to Pipeline** → choose pipeline + stage.
3. Repeat across a few tags/stages so the board looks full across columns.

---

## Troubleshooting
- **No Import button?** Ensure you're INSIDE a sub-account, not the agency view.
- **Custom fields didn't stick?** Create them first (Settings → Custom Fields), then re-run import and map to them.
- **Phones show as invalid?** They're already E.164 (`+1XXXXXXXXXX`); make sure the Phone column is mapped to the Phone field, not a text field.
- **Want to start over?** Contacts → filter tag `demo-data` → Bulk delete.
