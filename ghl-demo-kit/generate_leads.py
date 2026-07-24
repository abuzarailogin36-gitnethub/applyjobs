#!/usr/bin/env python3
"""
GHL Sub-Account Sample Data Generator
Generates realistic, DFW-localized, GoHighLevel-ready contact import CSVs
for five industry verticals. 60 leads per vertical.

Output: ghl-demo-kit/csv-imports/<industry>_leads.csv
Each CSV maps 1:1 to a GHL sub-account contact import.
"""

import csv
import random
import os
from datetime import datetime, timedelta

random.seed(4242)  # deterministic output so re-runs are stable

OUT_DIR = os.path.join(os.path.dirname(__file__), "csv-imports")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Shared DFW / North Texas localization pools
# ---------------------------------------------------------------------------
FIRST_NAMES = [
    "James", "Maria", "Robert", "Linda", "Michael", "Patricia", "David", "Jennifer",
    "Carlos", "Ashley", "Daniel", "Jessica", "Anthony", "Sarah", "Kevin", "Amanda",
    "Brian", "Melissa", "Jose", "Nicole", "Ryan", "Stephanie", "Eric", "Rebecca",
    "Jacob", "Laura", "Tyler", "Rachel", "Aaron", "Kayla", "Marcus", "Brittany",
    "Diego", "Emily", "Nathan", "Samantha", "Andre", "Destiny", "Hassan", "Priya",
    "Wei", "Fatima", "Luis", "Gabriela", "Tony", "Monica", "Chris", "Vanessa",
    "Derek", "Angela", "Omar", "Sofia", "Trevor", "Danielle", "Kyle", "Crystal",
    "Jamal", "Yolanda", "Vincent", "Heather",
]
LAST_NAMES = [
    "Smith", "Johnson", "Garcia", "Martinez", "Williams", "Rodriguez", "Brown",
    "Davis", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Nguyen", "Patel", "Kim", "Lee", "Perez",
    "Ramirez", "Torres", "Flores", "Rivera", "Reed", "Cook", "Morgan", "Bell",
    "Murphy", "Bailey", "Cooper", "Richardson", "Cox", "Howard", "Ward", "Brooks",
    "Sanders", "Price", "Bennett", "Wood", "Barnes", "Ross", "Henderson", "Coleman",
    "Jenkins", "Perry", "Powell", "Long", "Hughes", "Foster", "Bryant", "Alexander",
    "Russell", "Griffin", "Diaz", "Hayes", "Chen", "Ali",
]
DFW_CITIES = [
    ("Dallas", "75201"), ("Fort Worth", "76102"), ("Arlington", "76010"),
    ("Plano", "75023"), ("Irving", "75061"), ("Garland", "75040"),
    ("Frisco", "75034"), ("McKinney", "75069"), ("Denton", "76201"),
    ("Grand Prairie", "75050"), ("Mesquite", "75149"), ("Carrollton", "75006"),
    ("Richardson", "75080"), ("Lewisville", "75057"), ("Allen", "75002"),
    ("Flower Mound", "75028"), ("North Richland Hills", "76180"), ("Euless", "76039"),
    ("Rockwall", "75087"), ("Wylie", "75098"), ("Mansfield", "76063"),
    ("Cedar Hill", "75104"), ("Keller", "76248"), ("Coppell", "75019"),
]
STREETS = [
    "Oak Lawn Ave", "Preston Rd", "Belt Line Rd", "Coit Rd", "Legacy Dr",
    "Main St", "Camp Bowie Blvd", "Hulen St", "Josey Ln", "Custer Rd",
    "Eldorado Pkwy", "Hebron Pkwy", "Rufe Snow Dr", "Beltway Dr", "Marsh Ln",
    "Frankford Rd", "Park Blvd", "Independence Pkwy", "Gaylord Pkwy", "Ridge Rd",
]
AREA_CODES = ["214", "469", "972", "817", "682", "945"]

def phone():
    return f"+1{random.choice(AREA_CODES)}{random.randint(200,999)}{random.randint(1000,9999)}"

def full_name():
    return random.choice(FIRST_NAMES), random.choice(LAST_NAMES)

def email(fn, ln):
    dom = random.choice(["gmail.com", "yahoo.com", "outlook.com", "icloud.com", "hotmail.com"])
    style = random.randint(0, 3)
    if style == 0:
        local = f"{fn.lower()}.{ln.lower()}"
    elif style == 1:
        local = f"{fn.lower()}{ln.lower()}{random.randint(1,99)}"
    elif style == 2:
        local = f"{fn[0].lower()}{ln.lower()}"
    else:
        local = f"{ln.lower()}.{fn.lower()}{random.randint(1,9)}"
    return f"{local}@{dom}"

def address():
    city, zc = random.choice(DFW_CITIES)
    return f"{random.randint(100,9999)} {random.choice(STREETS)}", city, zc

def days_ago(maxd=90):
    d = datetime(2026, 7, 24) - timedelta(days=random.randint(0, maxd),
                                          hours=random.randint(0, 23),
                                          minutes=random.randint(0, 59))
    return d.strftime("%Y-%m-%d %H:%M")

def write_csv(name, headers, rows):
    path = os.path.join(OUT_DIR, name)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)
    print(f"  wrote {len(rows):>3} leads -> {name}")
    return path

# ---------------------------------------------------------------------------
# 1. AUTO REPAIR
# ---------------------------------------------------------------------------
def auto_repair(n=60):
    vehicles = [
        ("Toyota", "Camry"), ("Honda", "Accord"), ("Ford", "F-150"),
        ("Chevrolet", "Silverado"), ("Toyota", "RAV4"), ("Honda", "Civic"),
        ("Nissan", "Altima"), ("Ford", "Explorer"), ("Jeep", "Grand Cherokee"),
        ("Chevrolet", "Equinox"), ("Ram", "1500"), ("Hyundai", "Sonata"),
        ("Kia", "Sorento"), ("Subaru", "Outback"), ("GMC", "Sierra"),
        ("Toyota", "Tacoma"), ("Tesla", "Model 3"), ("BMW", "3 Series"),
    ]
    services = [
        ("Oil Change", 65), ("Brake Job - Front", 320), ("Check Engine Light", 140),
        ("AC Repair", 480), ("Transmission Flush", 210), ("Tire Rotation & Balance", 90),
        ("Timing Belt", 780), ("Battery Replacement", 185), ("State Inspection", 25),
        ("Suspension / Struts", 950), ("Coolant Leak Diagnosis", 130),
        ("Full 60k Service", 540), ("Alternator Replacement", 460),
    ]
    stages = ["New Inquiry", "Estimate Sent", "Approved - Scheduled",
              "In Service Bay", "Ready for Pickup", "Won - Paid", "Lost / No-show"]
    sources = ["Google Search", "Facebook Ad", "Referral", "Repeat Customer",
               "Yelp", "Nextdoor", "Website Form", "Missed Call Text-Back"]
    headers = ["First Name", "Last Name", "Email", "Phone", "Address", "City",
               "State", "Postal Code", "Country", "Contact Type", "Tags", "Source",
               "Date Added", "Vehicle Year", "Vehicle Make", "Vehicle Model",
               "License Plate State", "Service Requested", "Estimated Ticket",
               "Pipeline Stage", "Preferred Contact", "Notes"]
    rows = []
    for _ in range(n):
        fn, ln = full_name()
        st, city, zc = address()
        make, model = random.choice(vehicles)
        yr = random.randint(2008, 2025)
        svc, price = random.choice(services)
        price = int(price * random.uniform(0.85, 1.25))
        stage = random.choices(stages, weights=[22,16,14,8,7,25,8])[0]
        tags = [svc.split(" - ")[0].replace(" ", "-").lower(), f"{make.lower()}",
                random.choice(["new-customer", "repeat"]),
                random.choice(["warranty-followup", "service-reminder-90d", "review-request"])]
        notes = random.choice([
            f"Customer heard grinding noise when braking. {make} at ~{random.randint(30,140)}k miles.",
            "Wants earliest available Saturday slot. Price-sensitive.",
            "Fleet vehicle - needs invoice emailed for reimbursement.",
            "Referred by neighbor. First time here. Check-engine light on.",
            "AC not cooling - urgent, summer heat. Willing to pay for same-day.",
            "Declined last recommended service; follow up in 90 days.",
        ])
        rows.append([fn, ln, email(fn, ln), phone(), st, city, "TX", zc, "US",
                     "Lead", ", ".join(tags), random.choice(sources), days_ago(),
                     yr, make, model, "TX", svc, f"${price}", stage,
                     random.choice(["Text", "Call", "Email"]), notes])
    return write_csv("1_auto_repair_leads.csv", headers, rows)

# ---------------------------------------------------------------------------
# 2. HAIR SALON
# ---------------------------------------------------------------------------
def hair_salon(n=60):
    services = [
        ("Women's Cut & Style", 65), ("Men's Cut", 35), ("Full Highlights", 175),
        ("Balayage", 220), ("Root Touch-Up Color", 95), ("Keratin Treatment", 260),
        ("Blowout", 45), ("Bridal Updo + Trial", 300), ("Deep Conditioning", 40),
        ("Full Color + Cut", 155), ("Partial Highlights", 130), ("Gloss / Toner", 55),
    ]
    stylists = ["Ashley", "Bianca", "Destiny", "Gabriela", "Monica", "Priya", "Yolanda"]
    stages = ["New Lead", "Consultation Booked", "First Appointment",
              "Regular Client", "Rebooking Due", "Win-Back", "Lost"]
    sources = ["Instagram", "Google Search", "Walk-In", "Referral - Friend",
               "TikTok", "Yelp", "Website Booking", "Groupon"]
    headers = ["First Name", "Last Name", "Email", "Phone", "Address", "City",
               "State", "Postal Code", "Country", "Contact Type", "Tags", "Source",
               "Date Added", "Preferred Stylist", "Top Service", "Avg Ticket",
               "Visit Frequency", "Last Visit", "Pipeline Stage", "Preferred Contact", "Notes"]
    rows = []
    for _ in range(n):
        fn, ln = full_name()
        st, city, zc = address()
        svc, price = random.choice(services)
        price = int(price * random.uniform(0.9, 1.2))
        stage = random.choices(stages, weights=[20,12,12,26,14,8,8])[0]
        freq = random.choice(["Every 4 weeks", "Every 6 weeks", "Every 8 weeks",
                               "Every 12 weeks", "Special occasions only"])
        tags = [svc.split(" ")[0].lower(), random.choice(stylists).lower(),
                random.choice(["color-client", "cut-only", "vip"]),
                random.choice(["birthday-offer", "rebook-reminder", "referral-source"])]
        notes = random.choice([
            "Sensitive scalp - use ammonia-free color. Loves iced coffee, offer on arrival.",
            "Getting married in the fall - booked bridal trial. High-value.",
            "Came in on Groupon; nurture to full-price rebooking.",
            "No-showed once; send confirmation + deposit link next time.",
            "Refers lots of friends - flag as referral source, send thank-you card.",
            "Prefers early morning before work. Texts back fast.",
        ])
        rows.append([fn, ln, email(fn, ln), phone(), st, city, "TX", zc, "US",
                     "Lead", ", ".join(tags), random.choice(sources), days_ago(),
                     random.choice(stylists), svc, f"${price}", freq,
                     days_ago(120), stage, random.choice(["Text", "Email", "Call"]), notes])
    return write_csv("2_hair_salon_leads.csv", headers, rows)

# ---------------------------------------------------------------------------
# 3. NAIL SALON
# ---------------------------------------------------------------------------
def nail_salon(n=60):
    services = [
        ("Gel Manicure", 45), ("Acrylic Full Set", 60), ("Dip Powder", 55),
        ("Pedicure - Deluxe", 55), ("Mani + Pedi Combo", 85), ("Fill / Refill", 40),
        ("Nail Art (per nail)", 8), ("Polish Change", 20), ("Kids Mani", 25),
        ("Gel-X Extensions", 70), ("Paraffin Treatment", 30), ("Spa Pedicure", 65),
    ]
    techs = ["Kim", "Vanessa", "Crystal", "Sofia", "Danielle", "Fatima", "Wei"]
    stages = ["New Lead", "First Visit Booked", "First-Time Client",
              "Loyalty Member", "Rebooking Due", "Win-Back", "Lost"]
    sources = ["Instagram", "TikTok", "Walk-In", "Referral", "Google Maps",
               "Yelp", "Website Booking", "Facebook"]
    headers = ["First Name", "Last Name", "Email", "Phone", "Address", "City",
               "State", "Postal Code", "Country", "Contact Type", "Tags", "Source",
               "Date Added", "Preferred Tech", "Favorite Service", "Avg Ticket",
               "Visit Frequency", "Last Visit", "Pipeline Stage", "Preferred Contact", "Notes"]
    rows = []
    for _ in range(n):
        fn, ln = full_name()
        st, city, zc = address()
        svc, price = random.choice(services)
        price = int(max(price, price * random.uniform(0.9, 1.6)))
        stage = random.choices(stages, weights=[20,12,14,24,14,8,8])[0]
        freq = random.choice(["Every 2 weeks", "Every 3 weeks", "Every 4 weeks",
                               "Monthly", "Occasional"])
        tags = [svc.split(" ")[0].lower(), random.choice(techs).lower(),
                random.choice(["gel-client", "acrylic-client", "vip"]),
                random.choice(["loyalty-punch", "birthday-offer", "rebook-reminder"])]
        notes = random.choice([
            "Loves chrome & French tips. Books 2 weeks out consistently.",
            "First-timer from TikTok reel - nurture to loyalty program.",
            "Bride's party of 6 for October - group booking opportunity.",
            "Sensitive to strong smells - seat near ventilation.",
            "Often brings a friend; strong referral potential.",
            "Prefers Sunday afternoons. Responds to texts within minutes.",
        ])
        rows.append([fn, ln, email(fn, ln), phone(), st, city, "TX", zc, "US",
                     "Lead", ", ".join(tags), random.choice(sources), days_ago(),
                     random.choice(techs), svc, f"${price}", freq,
                     days_ago(90), stage, random.choice(["Text", "Instagram DM", "Call"]), notes])
    return write_csv("3_nail_salon_leads.csv", headers, rows)

# ---------------------------------------------------------------------------
# 4. INSURANCE AGENCY
# ---------------------------------------------------------------------------
def insurance(n=60):
    lines = [
        ("Auto", 1450), ("Home", 2100), ("Auto + Home Bundle", 3200),
        ("Term Life", 620), ("Whole Life", 1800), ("Renters", 240),
        ("Commercial Auto", 4100), ("General Liability (Small Biz)", 1650),
        ("Umbrella", 480), ("Motorcycle", 560), ("Boat / Watercraft", 720),
        ("Final Expense", 900),
    ]
    stages = ["New Quote Request", "Quoted", "Follow-Up / Nurture",
              "Application Sent", "Bound - Won", "Renewal Due", "Lost"]
    sources = ["Google Ads", "Referral - Existing Client", "Facebook Ad",
               "Website Quote Form", "Cold Lead List", "Realtor Partner",
               "Auto Dealer Partner", "Nextdoor"]
    carriers = ["Progressive", "Nationwide", "Travelers", "Safeco", "Foremost",
                "Mercury", "Bristol West", "Dairyland"]
    headers = ["First Name", "Last Name", "Email", "Phone", "Address", "City",
               "State", "Postal Code", "Country", "Contact Type", "Tags", "Source",
               "Date Added", "Line of Business", "Est Annual Premium",
               "Preferred Carrier", "Current Insurer", "Renewal Month",
               "Pipeline Stage", "Preferred Contact", "Notes"]
    rows = []
    for _ in range(n):
        fn, ln = full_name()
        st, city, zc = address()
        lob, prem = random.choice(lines)
        prem = int(prem * random.uniform(0.8, 1.3))
        stage = random.choices(stages, weights=[22,18,16,10,18,8,8])[0]
        tags = [lob.split(" ")[0].lower().replace("+", ""),
                random.choice(["hot", "warm", "cold"]),
                random.choice(["bundle-opportunity", "renewal-90d", "cross-sell-life"]),
                random.choice(["realtor-referral", "web-lead", "repeat-client"])]
        notes = random.choice([
            f"Shopping - current premium too high with {random.choice(carriers)}. Wants callback this week.",
            "Just bought a home (realtor referral). Needs home + auto bundle before closing.",
            "Price-shopping only; follow up 2 weeks before renewal.",
            "Small business owner - GL + commercial auto. Higher LTV, prioritize.",
            "Interested in term life after new baby. Cross-sell from auto policy.",
            "Bad prior claims history - quote carefully; still worth binding auto.",
        ])
        rows.append([fn, ln, email(fn, ln), phone(), st, city, "TX", zc, "US",
                     "Lead", ", ".join(tags), random.choice(sources), days_ago(),
                     lob, f"${prem}", random.choice(carriers), random.choice(carriers),
                     random.choice(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]),
                     stage, random.choice(["Call", "Text", "Email"]), notes])
    return write_csv("4_insurance_agency_leads.csv", headers, rows)

# ---------------------------------------------------------------------------
# 5. REAL ESTATE - LAND WHOLESALING / OFF-MARKET / INVESTORS
# ---------------------------------------------------------------------------
def real_estate(n=60):
    prop_types = ["Vacant Lot", "Raw Acreage", "SFH - Distressed", "SFH - Inherited",
                  "Duplex", "Tear-Down", "Rural Land", "Infill Lot", "Mobile Home + Land"]
    motivations = ["Inherited - out of state", "Tax delinquent", "Tired landlord",
                   "Pre-foreclosure", "Divorce", "Downsizing", "Relocating for job",
                   "Vacant / code violations", "Probate", "Behind on payments",
                   "Just wants it gone"]
    stages = ["New Lead", "Contact Attempted", "Appointment Set",
              "Offer Made", "Under Contract", "Assigned / Closed - Won", "Dead"]
    sources = ["Direct Mail - Yellow Letter", "Cold Text (Opted-In)", "PPC / Google",
               "Facebook Lead Ad", "Driving for Dollars", "Referral - Investor",
               "Bandit Sign", "Probate List", "Skip-Traced List"]
    exit_strats = ["Wholesale Assignment", "Double Close", "Novation",
                   "Buy & Hold", "Fix & Flip", "Owner JV"]
    headers = ["First Name", "Last Name", "Email", "Phone", "Address", "City",
               "State", "Postal Code", "Country", "Contact Type", "Tags", "Source",
               "Date Added", "Property Address", "County", "Property Type",
               "Motivation", "Asking Price", "Est ARV / Market", "Max Offer (MAO)",
               "Exit Strategy", "Pipeline Stage", "Preferred Contact", "Notes"]
    counties = ["Dallas", "Tarrant", "Collin", "Denton", "Rockwall", "Kaufman",
                "Ellis", "Johnson", "Parker", "Hunt"]
    rows = []
    for _ in range(n):
        fn, ln = full_name()
        st, city, zc = address()          # owner mailing address
        pst, pcity, pzc = address()       # subject property address
        ptype = random.choice(prop_types)
        motiv = random.choice(motivations)
        market = random.randint(70, 480) * 1000
        ask = int(market * random.uniform(0.75, 1.05))
        mao = int(market * random.uniform(0.45, 0.68))
        stage = random.choices(stages, weights=[26,18,12,12,10,10,12])[0]
        tags = [ptype.split(" ")[0].lower().replace("-", ""),
                motiv.split(" ")[0].lower(),
                random.choice(["hot", "warm", "cold"]),
                random.choice(["cash-buyer-ready", "needs-followup", "skip-traced"]),
                "land" if "Land" in ptype or "Lot" in ptype or "Acreage" in ptype else "residential"]
        notes = random.choice([
            f"Owner {motiv.lower()}. Open to fair cash offer, no agents. Send offer this week.",
            "Won't budge on price yet - drip nurture, follow up monthly.",
            "Wants quick close (<21 days). Line up cash buyer before locking up.",
            "Property has liens - title check needed before contract.",
            "Investor referral - already motivated. Move fast on appointment.",
            "Multiple heirs must agree (probate). Long nurture, high upside.",
        ])
        rows.append([fn, ln, email(fn, ln), phone(), st, city, "TX", zc, "US",
                     "Lead", ", ".join(tags), random.choice(sources), days_ago(),
                     f"{pst}, {pcity}, TX {pzc}", random.choice(counties), ptype, motiv,
                     f"${ask:,}", f"${market:,}", f"${mao:,}",
                     random.choice(exit_strats), stage,
                     random.choice(["Text", "Call", "Email"]), notes])
    return write_csv("5_real_estate_land_leads.csv", headers, rows)

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("Generating GHL sample data (DFW / North Texas)...\n")
    auto_repair()
    hair_salon()
    nail_salon()
    insurance()
    real_estate()
    print("\nDone. 5 CSVs ready in csv-imports/  (60 leads each = 300 total).")
