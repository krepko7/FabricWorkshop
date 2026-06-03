# Microsoft Fabric — Hands‑On Customer Workshop

A beginner‑friendly, end‑to‑end workshop that helps customers get comfortable with **Microsoft Fabric**. You will go from an empty tenant to a working analytics solution built on a sample **ISV star schema**: enabling Fabric, provisioning capacity, ingesting and transforming data in a **Lakehouse**, building a **semantic model**, securing data with **OneLake security**, sharing data externally with the ISV's own customers, connecting **ClickHouse Cloud** to **OneLake**, and (optionally) building a **Power BI** report with **Copilot**.

> **Who is this for?** People who have **never used Microsoft Fabric before**. Every module is written step‑by‑step and links to official Microsoft documentation so you can go deeper.

---

## 📋 What this workshop covers (summary)

By the end of this workshop you will have hands‑on experience with the core features of Microsoft Fabric:

| # | Module | What you'll learn |
|---|--------|-------------------|
| 00 | [Prerequisites](modules/00-prerequisites.md) | Enable Fabric in your tenant, create a Fabric **F8** capacity in the Azure portal, and grant another user rights to assign workspaces to the capacity. |
| 01 | [Getting started with Fabric](modules/01-getting-started.md) | Sign in to Fabric for the first time, create a **workspace**, and create a **Lakehouse**. |
| 02 | [Ingest data to your Lakehouse](modules/02-ingest-data.md) | Upload the sample CSV files, convert them to **Delta** tables, transform the fact table with **Dataflow Gen2**, and load files with a **Copy job**. |
| 03 | [Build a semantic model](modules/03-semantic-model.md) | Create a semantic model over the star schema, define the relationship, and add measures. |
| 04 | [Capacity access roles & OneLake security](modules/04-security-onelake.md) | Understand Fabric roles, workspace roles, and **OneLake data access roles** (RBAC). |
| 05 | [External data shares](modules/05-external-data-shares.md) | Share Lakehouse data in‑place with the ISV's customers using **external data sharing**. |
| 06 | [Connect ClickHouse Cloud to OneLake](modules/06-clickhouse-onelake.md) | Use ClickHouse Cloud's **"Connect a data catalog"** feature to query OneLake tables. |
| 07 | [(Optional) Power BI report with Copilot](modules/07-powerbi-copilot-optional.md) | Build a report on the star schema and use **Copilot** to generate it for you. |
| 08 | [Summary](modules/08-summary.md) | Recap everything you accomplished and where to go next. |

---

## 🧰 The scenario

You work with **Contoso ISV Analytics**, an independent software vendor (ISV) that sells a SaaS analytics product. Contoso wants to:

1. Land its subscription **sales data** in Microsoft Fabric.
2. Clean and model it as a **star schema** (a `sales_fact` table and a `date_dimension` table).
3. Report on it internally.
4. Securely **share curated data with its own customers** (data‑as‑a‑product).
5. Let customers query that data from **ClickHouse Cloud**.

The sample dataset lives in [`data/`](data/) — see [`data/README.md`](data/README.md) for the schema. A larger, multi‑dimension **compliance (GRC)** dataset is also provided in [`datafull/`](datafull/) for a more realistic star schema (1 fact + 8 dimensions) — see [`datafull/README.md`](datafull/README.md).

---

## ✅ Before you begin — what you need

- An **Azure subscription** where you can create resources (Contributor on a resource group is enough). See [Module 00](modules/00-prerequisites.md).
- A **Microsoft Entra ID (Azure AD)** account that is a **Fabric administrator** (or work with someone who is) to enable Fabric tenant settings.
- A modern browser. Microsoft Fabric runs at **<https://app.fabric.microsoft.com>**.
- About **2–3 hours** to complete the core modules (00–06). The optional module adds ~30 minutes.

> 💡 **No production tenant?** You can use a [Microsoft Fabric free trial](https://learn.microsoft.com/fabric/fundamentals/fabric-trial) for many modules, but the **external data sharing** and **capacity assignment** modules work best on a paid **F SKU** capacity, which Module 00 walks you through.

---

## 🚀 How to use this repo

1. **Clone or download** this repository.
   ```bash
   git clone <your-repo-url>
   cd fabricworkshop
   ```
2. Work through the modules **in order**, starting at [Module 00](modules/00-prerequisites.md). Each module has a **prerequisites**, **steps**, **verify**, and **learn more** section.
3. Keep the sample files in [`data/`](data/) handy — you'll upload them in Module 02.

---

## 🗂️ Repository layout

```
fabricworkshop/
├── README.md                 ← you are here
├── data/
│   ├── date_dimension.csv     ← sample date dimension (2024)
│   ├── sales_fact.csv         ← sample sales fact table
│   └── README.md              ← data dictionary / schema
├── datafull/                  ← richer compliance (GRC) star schema
│   ├── fact_control_assessment.csv   ← fact (8,000 rows)
│   ├── dim_*.csv              ← 8 dimensions (date, customer, framework, …)
│   └── README.md              ← data dictionary / schema
├── modules/
│   ├── 00-prerequisites.md
│   ├── 01-getting-started.md
│   ├── 02-ingest-data.md
│   ├── 03-semantic-model.md
│   ├── 04-security-onelake.md
│   ├── 05-external-data-shares.md
│   ├── 06-clickhouse-onelake.md
│   ├── 07-powerbi-copilot-optional.md
│   └── 08-summary.md
└── scripts/
    ├── generate_sample_data.py  ← regenerates the simple sales CSVs
    └── generate_datafull.py      ← regenerates the compliance (GRC) CSVs
```

---

## 📚 Key Microsoft documentation

- [Microsoft Fabric documentation home](https://learn.microsoft.com/fabric/)
- [What is Microsoft Fabric?](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview)
- [Microsoft Fabric end‑to‑end tutorials](https://learn.microsoft.com/fabric/fundamentals/end-to-end-tutorials)
- [Fabric terminology / concepts](https://learn.microsoft.com/fabric/fundamentals/fabric-terminology)
- [Microsoft Learn — Get started with Microsoft Fabric (free training)](https://learn.microsoft.com/training/paths/get-started-fabric/)

---

> ℹ️ **A note on the product UI:** Microsoft Fabric evolves quickly. Menu names and button placement may differ slightly from the screenshots/steps here. When in doubt, follow the linked Microsoft Learn article, which is kept current.

Ready? Start with **[Module 00 — Prerequisites »](modules/00-prerequisites.md)**
