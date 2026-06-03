# `datafull/` — Compliance (GRC) Sample Data

A richer **star schema** sample dataset for the workshop, modeling what a software **ISV** in the **compliance / GRC** (Governance, Risk & Compliance) space would have for its customers.

**Scenario:** *Contoso Trust Cloud* is a SaaS ISV whose platform lets customers run continuous **compliance assessments** of their controls against frameworks such as **SOC 2, ISO 27001, HIPAA, GDPR, PCI DSS, and NIST CSF**. Each assessment records a result, score, findings, risk, and remediation effort.

This folder contains **one fact table** and **eight dimension tables**, all with full referential integrity. It's a drop‑in alternative to the simpler [`../data`](../data/) dataset for learners who want a more realistic, multi‑dimension model (great for the **semantic model**, **security**, and **report** modules).

```
                         dim_date ─────────────┐ (DateKey, DueDateKey)
   dim_customer ───┐                           │
   dim_framework ──┤                           │
   dim_control ────┤        fact_control_assessment        ├── dim_status
   dim_assessor ───┤   (one row per control assessment)    ├── dim_risk
   dim_system ─────┘                           │
                                               │
        (each dimension joins to the fact on its surrogate key)
```

## Fact table

### `fact_control_assessment.csv` — 8,000 rows
One row per **control assessment event**: a specific control evaluated for a customer, on a system, by an assessor, on a date.

| Column | Type | Description |
|---|---|---|
| `AssessmentKey` | int | Primary key (one per assessment). |
| `DateKey` | int | FK → `dim_date.DateKey` — date the assessment was performed. |
| `DueDateKey` | int | FK → `dim_date.DateKey` — remediation due date (**blank** when nothing to remediate). |
| `CustomerKey` | int | FK → `dim_customer.CustomerKey`. |
| `FrameworkKey` | int | FK → `dim_framework.FrameworkKey`. |
| `ControlKey` | int | FK → `dim_control.ControlKey` (the control belongs to `FrameworkKey`). |
| `AssessorKey` | int | FK → `dim_assessor.AssessorKey`. |
| `SystemKey` | int | FK → `dim_system.SystemKey`. |
| `StatusKey` | int | FK → `dim_status.StatusKey`. |
| `RiskKey` | int | FK → `dim_risk.RiskKey`. |
| `ComplianceScore` | int | 0–100 score (correlates with status). |
| `FindingsCount` | int | Total findings raised. |
| `OpenFindingsCount` | int | Findings still open (≤ `FindingsCount`). |
| `EvidenceCount` | int | Pieces of evidence attached. |
| `RemediationDays` | int | Planned remediation window in days (0 when compliant). |
| `AssessmentEffortHours` | decimal | Effort spent performing the assessment. |
| `IsCompliant` | int | 1 if the result is *Compliant*, else 0. |

> **Measure ideas:** `Compliance Rate = AVERAGE(IsCompliant)`, `Avg Compliance Score`, `Total Open Findings`, `Assessments In Remediation`, `Effort Hours`.

## Dimension tables

### `dim_date.csv` — 731 rows
Calendar **2024–2025**. Columns: `DateKey` (`yyyymmdd` int), `Date`, `Day`, `Month`, `MonthName`, `Quarter`, `Year`, `DayOfWeek`, `DayName`, `IsWeekend`.

### `dim_customer.csv` — 40 rows
The ISV's customers (tenants).
`CustomerKey`, `CustomerName`, `Industry`, `Region`, `Country`, `CustomerTier` (`SMB`/`Mid-Market`/`Enterprise`), `EmployeeCount`, `ContractStartDate`, `IsActive`.

### `dim_framework.csv` — 6 rows
Compliance frameworks.
`FrameworkKey`, `FrameworkName` (SOC 2, ISO/IEC 27001, HIPAA, GDPR, PCI DSS, NIST CSF), `Version`, `Category`, `Authority`.

### `dim_control.csv` — 60 rows
Individual controls (10 per framework).
`ControlKey`, `ControlCode` (e.g., `CC1.1`, `A.8.3`, `Req 3.4`), `ControlName`, `FrameworkKey` (the owning framework), `ControlDomain`, `ControlType` (`Preventive`/`Detective`/`Corrective`), `IsAutomatable`.

### `dim_assessor.csv` — 24 rows
Users who perform assessments.
`AssessorKey`, `AssessorName`, `Email`, `Role`, `Team`, `IsExternalAuditor`.

### `dim_system.csv` — 50 rows
Systems / assets under assessment.
`SystemKey`, `SystemName`, `SystemType`, `Environment` (`Production`/`Staging`/`Development`), `CloudProvider`, `Criticality` (`Low`→`Critical`), `HostsPII`.

### `dim_status.csv` — 5 rows
Assessment result status.
`StatusKey`, `StatusName` (Compliant, Partially Compliant, Non-Compliant, In Remediation, Not Assessed), `IsPassing`, `SortOrder`.

### `dim_risk.csv` — 4 rows
Risk levels.
`RiskKey`, `RiskLevel` (Low/Medium/High/Critical), `RiskScore`, `RiskGuidance`.

## Relationships (for the semantic model)

All relationships are **many‑to‑one** from the fact to each dimension, **single** cross‑filter direction:

| From (fact) | To (dimension) | On |
|---|---|---|
| `fact_control_assessment[DateKey]` | `dim_date[DateKey]` | assessment date (active) |
| `fact_control_assessment[DueDateKey]` | `dim_date[DateKey]` | due date (inactive — use `USERELATIONSHIP`) |
| `fact_control_assessment[CustomerKey]` | `dim_customer[CustomerKey]` | |
| `fact_control_assessment[FrameworkKey]` | `dim_framework[FrameworkKey]` | |
| `fact_control_assessment[ControlKey]` | `dim_control[ControlKey]` | |
| `fact_control_assessment[AssessorKey]` | `dim_assessor[AssessorKey]` | |
| `fact_control_assessment[SystemKey]` | `dim_system[SystemKey]` | |
| `fact_control_assessment[StatusKey]` | `dim_status[StatusKey]` | |
| `fact_control_assessment[RiskKey]` | `dim_risk[RiskKey]` | |

> 💡 Because `dim_date` is referenced twice (assessment date and due date), create **two** relationships to it and mark one **inactive**; activate it in measures with `USERELATIONSHIP`.

## Fabric Data Agent

A ready-to-use grounding/instructions file for a **Microsoft Fabric Data Agent** is provided in [`data-agent-instructions.md`](data-agent-instructions.md). It describes every table and column, the join relationships, business definitions (compliance rate, open findings, overdue remediation, etc.), and example questions — paste it into the agent's **Instructions**.

## Using this data in the workshop

Upload these CSVs to your Lakehouse and **Load to Tables** exactly as in [Module 02](../modules/02-ingest-data.md), then build a semantic model ([Module 03](../modules/03-semantic-model.md)) using the relationships above. It pairs especially well with:
- **OneLake security** ([Module 04](../modules/04-security-onelake.md)) — restrict by `dim_customer` so each customer sees only their rows.
- **External data shares** ([Module 05](../modules/05-external-data-shares.md)) — deliver per‑customer compliance results.
- **Power BI + Copilot** ([Module 07](../modules/07-powerbi-copilot-optional.md)) — e.g., *"Show compliance rate by framework and open findings by risk level."*

## Regenerating the data

```bash
python scripts/generate_datafull.py
```

The script uses a fixed random seed, so it always reproduces the same data with full referential integrity.
