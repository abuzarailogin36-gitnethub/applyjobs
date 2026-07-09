#!/usr/bin/env python3
"""Build the job-application tracker workbook (Job Applications - Mir Ali.xlsx)."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

NAVY = "1F3864"
BLUE = "2F5496"
LIGHT = "D9E1F2"
GREY = "F2F2F2"
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
hdr_font = Font(bold=True, color="FFFFFF", size=11)
hdr_fill = PatternFill("solid", fgColor=BLUE)
wrap = Alignment(vertical="top", wrap_text=True)
wrap_top = Alignment(vertical="top", wrap_text=True, horizontal="left")

# ---------------------------------------------------------------- Applications
ws = wb.active
ws.title = "Applications"

cols = ["#", "Company", "Role", "Location", "Work Mode", "Salary Range",
        "Posted", "Resume to Use", "Apply Link", "Status", "Date Applied", "Notes"]
widths = [4, 14, 40, 12, 12, 20, 12, 26, 46, 16, 14, 34]

# priority, company, role, location, mode, salary, posted, resume, url, status, date, notes
rows = [
    [1, "Capital One", "Sr. Manager, Project Management", "Plano, TX", "Hybrid",
     "$161,500 - $184,300", "05/04/2026", "Mir Ali - Program Manager",
     "https://www.capitalonecareers.com/job/plano/sr-manager-project-management/1732/94702177136",
     "Not started", "", "Top comp + title step-up. Lead with PMO governance & P&L."],
    [2, "McKesson", "Sr. Program Manager", "Irving, TX", "Hybrid (DFW)",
     "Confirm on listing", "07/02/2026", "Mir Ali - Program Manager",
     "https://careers.mckesson.com/en/job/irving/sr-program-manager/733/97240114368",
     "Not started", "", "Freshly posted. Healthcare fit: Xerox HIX experience."],
    [3, "Capital One", "Manager, Project Manager - Servicing", "Plano, TX", "Hybrid",
     "$138,100 - $157,700", "02/24/2026", "Mir Ali - Program Manager",
     "https://www.capitalonecareers.com/job/plano/manager-project-manager-servicing/1732/92091689568",
     "Not started", "", "Financial services delivery fit (Northern Trust)."],
    [4, "Capital One", "Manager, Project Manager - Sales", "Plano, TX", "Hybrid",
     "$138,100 - $157,700", "04/06/2026", "Mir Ali - Program Manager",
     "https://www.capitalonecareers.com/job/plano/manager-project-manager-sales/1732/93649703120",
     "Not started", "", "Cross-functional / e-commerce angle (Verizon.com)."],
    [5, "Capital One", "Manager, Project Manager - Financial Services Command Center",
     "Plano, TX", "Hybrid", "$138,100 - $157,700", "2026", "Mir Ali - Program Manager",
     "https://www.capitalonecareers.com/job/plano/manager-project-manager-financial-services-command-center/1732/88163808160",
     "Not started", "", "Risk detection / ops governance fit."],
    [6, "McKesson", "Lead Project Manager - Finance (P5)", "Irving, TX", "Hybrid",
     "Confirm on listing", "2026", "Mir Ali - Program Manager",
     "https://careers.mckesson.com/en/job/irving/lead-project-manager-finance-p5/733/78083446848",
     "Not started", "", "Finance PM. Budget/P&L + American Airlines $14.5M portfolio."],
    [7, "McKesson", "Strategic Program Manager - Supply Chain", "Irving, TX", "Hybrid (2 days)",
     "Confirm on listing", "05/08/2026", "Mir Ali - Program Manager",
     "https://careers.mckesson.com/en/job/irving/strategic-program-manager-supply-chain/733/94841045392",
     "Not started", "", "Logistics fit: Schneider transportation experience."],
    [8, "McKesson", "Senior IT Project Manager", "Texas", "Confirm",
     "Confirm on listing", "2026", "Mir Ali - Program Manager",
     "https://careers.mckesson.com/en/job/texas/senior-it-project-manager/733/95130872400",
     "Not started", "", "Enterprise IT PMO fit (Northern Trust)."],
    [9, "McKesson", "Sr. Program Manager, HR Strategy & Governance", "Irving, TX", "Hybrid",
     "Confirm on listing", "06/05/2026", "Mir Ali - Program Manager",
     "https://careers.mckesson.com/en/job/irving/sr-program-manager-hr-strategy-and-governance/733/96037901952",
     "Not started", "", "Governance/change-management angle."],
    [10, "Capital One", "Manager, Project Manager - Market Community Engagement (TX & PNW)",
     "Dallas, TX", "Hybrid", "$132,800 - $151,600", "2026", "Mir Ali - Program Manager",
     "https://www.capitalonecareers.com/job/dallas/manager-project-manager-market-community-engagement-lead-texas-and-pacific-northwest/1732/85703272832",
     "Not started", "", "Lower band - stretch only if interested."],
]

ws.append(cols)
for c in range(1, len(cols) + 1):
    cell = ws.cell(row=1, column=c)
    cell.font = hdr_font
    cell.fill = hdr_fill
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    cell.border = border

for r in rows:
    ws.append(r)

# style body + hyperlink
for ri in range(2, len(rows) + 2):
    for ci in range(1, len(cols) + 1):
        cell = ws.cell(row=ri, column=ci)
        cell.border = border
        cell.alignment = wrap
        if ri % 2 == 0:
            cell.fill = PatternFill("solid", fgColor=GREY)
    link = ws.cell(row=ri, column=9)
    link.hyperlink = link.value
    link.value = "Open posting"
    link.font = Font(color="0563C1", underline="single")

for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"
ws.row_dimensions[1].height = 30

# Status dropdown
dv = DataValidation(type="list",
                    formula1='"Not started,In progress,Applied,Interview,Rejected,Offer"',
                    allow_blank=True)
ws.add_data_validation(dv)
dv.add(f"J2:J{len(rows)+1}")

# ------------------------------------------------------------------ Answer Key
ak = wb.create_sheet("Answer Key")
ak.append(["Field", "Answer"])
ak_rows = [
    ("Full name", "Mir M. Ali"),
    ("Email", "mirali36@gmail.com"),
    ("Phone", "972-372-4805"),
    ("Current location", "Plano, Texas 75094"),
    ("Current address", "5509 Snowberry Dr, Plano, TX 75094"),
    ("Preferred job location", "Dallas-Fort Worth Metroplex"),
    ("Open to remote", "Yes"),
    ("Job type", "Full-time, Contract, or Part-time"),
    ("Desired salary", "$140,000+  (use $175,000 for the Sr. Manager role)"),
    ("Earliest start date", "ASAP"),
    ("Legally authorized to work in US?", "Yes"),
    ("Require visa sponsorship (now or future)?", "No"),
    ("Legal status in USA", "Green Card / Permanent Resident"),
    ("Country of citizenship", "India"),
    ("Country of residence", "United States of America"),
    ("Willing to do full background check?", "Yes"),
    ("Highest education", "Bachelor of Technology (Electronics Engineering)"),
    ("University", "JNT University"),
    ("Graduation year", "2004"),
    ("Certifications", "PMP, CSM, SAFe POPM, Harvard Business School (Entrepreneur Essentials)"),
    ("Years of experience", "18+ years"),
    ("Veteran status", "Not a veteran"),
    ("Gender", "Male"),
    ("Race / ethnicity", "Asian (Indian)"),
    ("Hispanic or Latino?", "No"),
    ("Date of birth (only if required)", "Aug 09, 1982"),
]
for row in ak_rows:
    ak.append(row)
for c in range(1, 3):
    cell = ak.cell(row=1, column=c)
    cell.font = hdr_font
    cell.fill = hdr_fill
    cell.border = border
for ri in range(2, len(ak_rows) + 2):
    for ci in range(1, 3):
        cell = ak.cell(row=ri, column=ci)
        cell.border = border
        cell.alignment = wrap_top
        if ri % 2 == 0:
            cell.fill = PatternFill("solid", fgColor=GREY)
    ak.cell(row=ri, column=1).font = Font(bold=True)
ak.column_dimensions["A"].width = 34
ak.column_dimensions["B"].width = 60
ak.freeze_panes = "A2"

# ----------------------------------------------------------- Cover / blurbs
cb = wb.create_sheet("Cover Blurbs")
cb.append(["Use for", "Paste text"])
blurbs = [
    ("Default (all PM roles)",
     "Program/Project Manager with 18+ years in financial services, healthcare, and "
     "logistics - PMP, CSM, and SAFe certified, with governance, P&L, and risk ownership "
     "on multi-million-dollar portfolios (Northern Trust, American Airlines, Schneider). "
     "Plano-based, no sponsorship required, available to start immediately."),
    ("Sr. Manager / portfolio roles",
     "Senior program/project leader with 18+ years owning multi-million-dollar portfolios "
     "and PMO governance across financial services, healthcare, and logistics. PMP, CSM, "
     "and SAFe certified; ran a $14.5M IT-financial portfolio through a merger (American "
     "Airlines), enterprise transformation at Northern Trust, and a $20M+ portfolio at "
     "New Door. Plano-based, no sponsorship required, available immediately."),
    ("McKesson / healthcare roles",
     "Senior IT project manager with 18+ years delivering enterprise and regulated-industry "
     "programs, including a $7.5M application-development contract for the State of Nevada "
     "Health Insurance Exchange and infrastructure/security delivery in Northern Trust's IT "
     "PMO. PMP, CSM, and SAFe certified. DFW-based, no sponsorship required, available "
     "immediately."),
]
for row in blurbs:
    cb.append(row)
for c in range(1, 3):
    cell = cb.cell(row=1, column=c)
    cell.font = hdr_font
    cell.fill = hdr_fill
    cell.border = border
for ri in range(2, len(blurbs) + 2):
    for ci in range(1, 3):
        cell = cb.cell(row=ri, column=ci)
        cell.border = border
        cell.alignment = wrap_top
    cb.cell(row=ri, column=1).font = Font(bold=True)
cb.column_dimensions["A"].width = 28
cb.column_dimensions["B"].width = 95
cb.freeze_panes = "A2"

out = "Job Applications - Mir Ali.xlsx"
wb.save(out)
print("wrote", out)
