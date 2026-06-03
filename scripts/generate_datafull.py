"""Generate a richer compliance-domain star schema for the Fabric workshop.

Scenario: "Contoso Trust Cloud" is a SaaS ISV that sells a GRC (Governance,
Risk & Compliance) platform. Its customers run continuous compliance
assessments of their controls against frameworks such as SOC 2, ISO 27001,
HIPAA, GDPR, PCI DSS and NIST CSF.

This produces ONE fact table and SEVERAL dimension tables in ../datafull:

  Fact:
    fact_control_assessment.csv   - one row per control assessment event

  Dimensions:
    dim_date.csv        - calendar 2024-2025
    dim_customer.csv    - the ISV's customers (tenants)
    dim_framework.csv   - compliance frameworks
    dim_control.csv     - individual controls (belong to a framework)
    dim_assessor.csv    - users who perform assessments
    dim_system.csv      - systems / assets being assessed
    dim_status.csv      - assessment result status
    dim_risk.csv        - risk levels

All tables share referential integrity and a fixed random seed so the
output is reproducible.
"""
import csv
import os
import random
from datetime import date, timedelta

random.seed(2024)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "datafull")
os.makedirs(OUT, exist_ok=True)


def write_csv(name, fieldnames, rows):
    if not name.endswith(".csv"):
        name = name + ".csv"
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"  {name:32s} {len(rows):>6,} rows")


# ---------------------------------------------------------------------------
# dim_date  (2024-01-01 .. 2025-12-31)
# ---------------------------------------------------------------------------
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
        "Saturday", "Sunday"]

date_rows = []
d = date(2024, 1, 1)
end = date(2025, 12, 31)
while d <= end:
    q = (d.month - 1) // 3 + 1
    dow = d.weekday()
    date_rows.append({
        "DateKey": int(d.strftime("%Y%m%d")),
        "Date": d.isoformat(),
        "Day": d.day,
        "Month": d.month,
        "MonthName": MONTHS[d.month - 1],
        "Quarter": f"Q{q}",
        "Year": d.year,
        "DayOfWeek": dow + 1,
        "DayName": DAYS[dow],
        "IsWeekend": "TRUE" if dow >= 5 else "FALSE",
    })
    d += timedelta(days=1)
write_csv("dim_date",
          ["DateKey", "Date", "Day", "Month", "MonthName", "Quarter",
           "Year", "DayOfWeek", "DayName", "IsWeekend"],
          date_rows)
date_keys = [r["DateKey"] for r in date_rows]
date_index = {r["DateKey"]: date(r["Year"], r["Month"], r["Day"]) for r in date_rows}
key_by_date = {v: k for k, v in date_index.items()}

# ---------------------------------------------------------------------------
# dim_customer
# ---------------------------------------------------------------------------
INDUSTRIES = ["Healthcare", "Financial Services", "Technology", "Retail",
              "Manufacturing", "Government", "Education", "Energy"]
REGIONS = {
    "North America": ["United States", "Canada"],
    "EMEA": ["United Kingdom", "Germany", "France", "Netherlands"],
    "APAC": ["Australia", "Japan", "Singapore", "India"],
    "LATAM": ["Brazil", "Mexico"],
}
TIERS = ["SMB", "Mid-Market", "Enterprise"]
CUST_PREFIX = ["Northwind", "Fabrikam", "Tailspin", "Wingtip", "Adventure",
               "Litware", "Proseware", "Coho", "Margie", "Alpine", "Wide World",
               "Trey", "Lucerne", "Fourth Coffee", "Graphic Design", "Blue Yonder",
               "VanArsdel", "Relecloud", "Woodgrove", "Contoso Sub"]
CUST_SUFFIX = ["Health", "Bank", "Labs", "Retail", "Systems", "Group", "Corp",
               "Industries", "Partners", "Holdings"]

customer_rows = []
used_names = set()
for i in range(1, 41):
    region = random.choice(list(REGIONS.keys()))
    country = random.choice(REGIONS[region])
    name = f"{random.choice(CUST_PREFIX)} {random.choice(CUST_SUFFIX)}"
    while name in used_names:
        name = f"{random.choice(CUST_PREFIX)} {random.choice(CUST_SUFFIX)}"
    used_names.add(name)
    tier = random.choices(TIERS, weights=[4, 4, 3])[0]
    emp = {"SMB": (20, 250), "Mid-Market": (250, 2500),
           "Enterprise": (2500, 60000)}[tier]
    start = date(random.randint(2020, 2024), random.randint(1, 12),
                 random.randint(1, 28))
    customer_rows.append({
        "CustomerKey": 1000 + i,
        "CustomerName": name,
        "Industry": random.choice(INDUSTRIES),
        "Region": region,
        "Country": country,
        "CustomerTier": tier,
        "EmployeeCount": random.randint(*emp),
        "ContractStartDate": start.isoformat(),
        "IsActive": "TRUE" if random.random() > 0.08 else "FALSE",
    })
write_csv("dim_customer",
          ["CustomerKey", "CustomerName", "Industry", "Region", "Country",
           "CustomerTier", "EmployeeCount", "ContractStartDate", "IsActive"],
          customer_rows)
customer_keys = [r["CustomerKey"] for r in customer_rows]

# ---------------------------------------------------------------------------
# dim_framework
# ---------------------------------------------------------------------------
frameworks = [
    (1, "SOC 2", "2017 TSC", "Security & Trust", "AICPA"),
    (2, "ISO/IEC 27001", "2022", "Information Security", "ISO"),
    (3, "HIPAA", "Security Rule", "Healthcare Privacy", "HHS"),
    (4, "GDPR", "2016/679", "Data Privacy", "European Union"),
    (5, "PCI DSS", "v4.0", "Payment Security", "PCI SSC"),
    (6, "NIST CSF", "2.0", "Cybersecurity", "NIST"),
]
framework_rows = [{
    "FrameworkKey": k, "FrameworkName": n, "Version": v,
    "Category": c, "Authority": a,
} for (k, n, v, c, a) in frameworks]
write_csv("dim_framework",
          ["FrameworkKey", "FrameworkName", "Version", "Category", "Authority"],
          framework_rows)

# ---------------------------------------------------------------------------
# dim_control  (each control belongs to a framework)
# ---------------------------------------------------------------------------
DOMAINS = ["Access Control", "Encryption & Key Management", "Logging & Monitoring",
           "Risk Management", "Incident Response", "Data Protection",
           "Vendor Management", "Business Continuity", "Change Management",
           "Physical Security"]
CONTROL_TYPES = ["Preventive", "Detective", "Corrective"]
# Code prefixes per framework to make codes look realistic
CODE_PATTERNS = {
    1: lambda i: f"CC{(i % 7) + 1}.{(i % 9) + 1}",       # SOC 2 Common Criteria
    2: lambda i: f"A.{(i % 14) + 5}.{(i % 20) + 1}",     # ISO 27001 Annex A
    3: lambda i: f"§164.{308 + (i % 5)}(a)({(i % 8) + 1})",  # HIPAA Security Rule
    4: lambda i: f"Art.{[5,6,25,28,30,32,33,35][i % 8]}",   # GDPR Articles
    5: lambda i: f"Req {(i % 12) + 1}.{(i % 6) + 1}",    # PCI DSS Requirements
    6: lambda i: f"{['GV','ID','PR','DE','RS','RC'][i % 6]}.{(i % 5) + 1}",  # NIST CSF
}
CONTROL_NAMES = [
    "Multi-Factor Authentication", "Least Privilege Access Reviews",
    "Data-at-Rest Encryption", "Data-in-Transit Encryption", "Key Rotation",
    "Centralized Audit Logging", "Security Event Monitoring",
    "Annual Risk Assessment", "Vendor Risk Due Diligence",
    "Incident Response Plan", "Breach Notification Process",
    "Data Retention & Disposal", "Backup & Recovery Testing",
    "Change Approval Workflow", "Vulnerability Scanning",
    "Penetration Testing", "Security Awareness Training",
    "Physical Access Controls", "Network Segmentation",
    "Endpoint Protection", "Privacy Impact Assessment",
    "Data Subject Access Requests", "Secure SDLC Review",
    "Configuration Hardening", "Disaster Recovery Plan",
]

control_rows = []
ck = 0
for fk, *_ in frameworks:
    for j in range(10):  # 10 controls per framework -> 60 total
        ck += 1
        name = CONTROL_NAMES[(ck - 1) % len(CONTROL_NAMES)]
        control_rows.append({
            "ControlKey": 5000 + ck,
            "ControlCode": CODE_PATTERNS[fk](j),
            "ControlName": name,
            "FrameworkKey": fk,
            "ControlDomain": DOMAINS[(ck - 1) % len(DOMAINS)],
            "ControlType": CONTROL_TYPES[ck % 3],
            "IsAutomatable": "TRUE" if random.random() > 0.45 else "FALSE",
        })
write_csv("dim_control",
          ["ControlKey", "ControlCode", "ControlName", "FrameworkKey",
           "ControlDomain", "ControlType", "IsAutomatable"],
          control_rows)
controls_by_framework = {}
for c in control_rows:
    controls_by_framework.setdefault(c["FrameworkKey"], []).append(c["ControlKey"])

# ---------------------------------------------------------------------------
# dim_assessor
# ---------------------------------------------------------------------------
FIRST = ["Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Jamie",
         "Avery", "Quinn", "Sydney", "Dakota", "Reese", "Harper", "Rowan",
         "Skyler", "Emerson", "Finley", "Hayden", "Kendall", "Logan",
         "Parker", "Sawyer", "Drew", "Elliot"]
LAST = ["Singh", "Garcia", "Chen", "Khan", "Müller", "Rossi", "Nguyen",
        "Kowalski", "Andersson", "Okafor", "Yamamoto", "Silva", "Dubois",
        "Novak", "Costa", "Haas", "Ivanov", "Reyes", "Park", "Cohen"]
ROLES = ["Compliance Analyst", "Lead Auditor", "Compliance Manager",
         "Security Engineer", "GRC Consultant"]
TEAMS = ["Audit", "Security Assurance", "Privacy Office", "Customer Success"]

assessor_rows = []
used_emails = set()
for i in range(1, 25):
    fn, ln = random.choice(FIRST), random.choice(LAST)
    email = f"{fn.lower()}.{ln.lower()}@contoso-trust.com"
    suffix = 1
    base = email
    while email in used_emails:
        suffix += 1
        email = base.replace("@", f"{suffix}@")
    used_emails.add(email)
    assessor_rows.append({
        "AssessorKey": 700 + i,
        "AssessorName": f"{fn} {ln}",
        "Email": email,
        "Role": random.choice(ROLES),
        "Team": random.choice(TEAMS),
        "IsExternalAuditor": "TRUE" if random.random() > 0.75 else "FALSE",
    })
write_csv("dim_assessor",
          ["AssessorKey", "AssessorName", "Email", "Role", "Team",
           "IsExternalAuditor"],
          assessor_rows)
assessor_keys = [r["AssessorKey"] for r in assessor_rows]

# ---------------------------------------------------------------------------
# dim_system  (assets under assessment)
# ---------------------------------------------------------------------------
SYS_TYPES = ["Web Application", "Database", "API Service", "Cloud Storage",
             "Identity Provider", "Network Device", "Container Platform",
             "Data Warehouse"]
ENVIRONMENTS = ["Production", "Staging", "Development"]
CLOUDS = ["Azure", "AWS", "GCP", "On-Premises"]
CRITICALITY = ["Low", "Medium", "High", "Critical"]
SYS_BASENAMES = ["Billing", "Identity", "Customer Portal", "Analytics", "Payments",
                 "Messaging", "Reporting", "Ingestion", "Audit", "Notification",
                 "Search", "Scheduler", "Vault", "Gateway", "Catalog"]

system_rows = []
for i in range(1, 51):
    base = random.choice(SYS_BASENAMES)
    stype = random.choice(SYS_TYPES)
    system_rows.append({
        "SystemKey": 9000 + i,
        "SystemName": f"{base} {stype.split()[0]}",
        "SystemType": stype,
        "Environment": random.choices(ENVIRONMENTS, weights=[6, 2, 2])[0],
        "CloudProvider": random.choice(CLOUDS),
        "Criticality": random.choices(CRITICALITY, weights=[2, 4, 3, 2])[0],
        "HostsPII": "TRUE" if random.random() > 0.5 else "FALSE",
    })
write_csv("dim_system",
          ["SystemKey", "SystemName", "SystemType", "Environment",
           "CloudProvider", "Criticality", "HostsPII"],
          system_rows)
system_keys = [r["SystemKey"] for r in system_rows]

# ---------------------------------------------------------------------------
# dim_status
# ---------------------------------------------------------------------------
status_defs = [
    (1, "Compliant", "TRUE", 1),
    (2, "Partially Compliant", "FALSE", 2),
    (3, "Non-Compliant", "FALSE", 3),
    (4, "In Remediation", "FALSE", 4),
    (5, "Not Assessed", "FALSE", 0),
]
status_rows = [{
    "StatusKey": k, "StatusName": n, "IsPassing": p, "SortOrder": s,
} for (k, n, p, s) in status_defs]
write_csv("dim_status",
          ["StatusKey", "StatusName", "IsPassing", "SortOrder"], status_rows)

# ---------------------------------------------------------------------------
# dim_risk
# ---------------------------------------------------------------------------
risk_defs = [
    (1, "Low", 1, "Acceptable with monitoring"),
    (2, "Medium", 2, "Mitigation recommended"),
    (3, "High", 3, "Mitigation required"),
    (4, "Critical", 4, "Immediate action required"),
]
risk_rows = [{
    "RiskKey": k, "RiskLevel": n, "RiskScore": s, "RiskGuidance": g,
} for (k, n, s, g) in risk_defs]
write_csv("dim_risk",
          ["RiskKey", "RiskLevel", "RiskScore", "RiskGuidance"], risk_rows)

# ---------------------------------------------------------------------------
# fact_control_assessment
# ---------------------------------------------------------------------------
# Status distribution and the measures that correlate with each status.
STATUS_WEIGHTS = [55, 18, 12, 8, 7]      # aligns with status_defs order
STATUS_KEYS = [1, 2, 3, 4, 5]

# Each customer subscribes to a subset of frameworks.
customer_frameworks = {
    ck: random.sample([1, 2, 3, 4, 5, 6], k=random.randint(2, 4))
    for ck in customer_keys
}

assessment_dates = [d for d in date_index.values()]

fact_fields = [
    "AssessmentKey", "DateKey", "DueDateKey", "CustomerKey", "FrameworkKey",
    "ControlKey", "AssessorKey", "SystemKey", "StatusKey", "RiskKey",
    "ComplianceScore", "FindingsCount", "OpenFindingsCount", "EvidenceCount",
    "RemediationDays", "AssessmentEffortHours", "IsCompliant",
]

fact_rows = []
for i in range(1, 8001):
    cust = random.choice(customer_keys)
    fw = random.choice(customer_frameworks[cust])
    control = random.choice(controls_by_framework[fw])
    assessor = random.choice(assessor_keys)
    system = random.choice(system_keys)
    status = random.choices(STATUS_KEYS, weights=STATUS_WEIGHTS)[0]

    assess_date = random.choice(assessment_dates)
    date_key = key_by_date[assess_date]

    if status == 1:        # Compliant
        score = random.randint(85, 100)
        findings = random.randint(0, 1)
        open_findings = 0
        rem_days = 0
        risk = random.choices([1, 2, 3, 4], weights=[55, 30, 12, 3])[0]
    elif status == 2:      # Partially Compliant
        score = random.randint(60, 84)
        findings = random.randint(1, 4)
        open_findings = random.randint(0, findings)
        rem_days = random.randint(15, 90)
        risk = random.choices([1, 2, 3, 4], weights=[15, 45, 30, 10])[0]
    elif status == 3:      # Non-Compliant
        score = random.randint(15, 59)
        findings = random.randint(3, 10)
        open_findings = random.randint(1, findings)
        rem_days = random.randint(30, 120)
        risk = random.choices([1, 2, 3, 4], weights=[5, 20, 45, 30])[0]
    elif status == 4:      # In Remediation
        score = random.randint(40, 70)
        findings = random.randint(2, 6)
        open_findings = random.randint(1, findings)
        rem_days = random.randint(20, 100)
        risk = random.choices([1, 2, 3, 4], weights=[10, 35, 40, 15])[0]
    else:                  # Not Assessed
        score = 0
        findings = 0
        open_findings = 0
        rem_days = 0
        risk = random.choices([1, 2, 3, 4], weights=[40, 35, 20, 5])[0]

    if rem_days > 0:
        due = assess_date + timedelta(days=rem_days)
        if due > end:
            due = end
        due_key = key_by_date[due]
    else:
        due_key = ""

    fact_rows.append({
        "AssessmentKey": 100000 + i,
        "DateKey": date_key,
        "DueDateKey": due_key,
        "CustomerKey": cust,
        "FrameworkKey": fw,
        "ControlKey": control,
        "AssessorKey": assessor,
        "SystemKey": system,
        "StatusKey": status,
        "RiskKey": risk,
        "ComplianceScore": score,
        "FindingsCount": findings,
        "OpenFindingsCount": open_findings,
        "EvidenceCount": random.randint(0, 12) if status != 5 else 0,
        "RemediationDays": rem_days,
        "AssessmentEffortHours": round(random.uniform(0.5, 16.0), 1),
        "IsCompliant": 1 if status == 1 else 0,
    })
write_csv("fact_control_assessment", fact_fields, fact_rows)

print("\nDone. All files written to datafull/")
