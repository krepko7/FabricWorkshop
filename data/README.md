# Sample Data — ISV Star Schema

These two CSV files are the sample dataset used throughout the workshop. They model a small **star schema** for a fictional ISV, **Contoso ISV Analytics**, that sells a SaaS analytics product and wants to analyze its subscription sales.

A star schema has one **fact** table (the measurements/events) surrounded by **dimension** tables (the descriptive context). Here we provide one fact table and one date dimension.

```
            +----------------------+
            |   date_dimension     |   (dimension)
            |  DateKey (PK)        |
            +----------+-----------+
                       |
                       | DateKey
                       v
            +----------------------+
            |     sales_fact       |   (fact)
            |  SalesKey (PK)       |
            |  DateKey (FK) -------+--> date_dimension.DateKey
            +----------------------+
```

## `date_dimension.csv`

One row per calendar day for **2024** (366 rows — 2024 is a leap year).

| Column | Type | Description |
|---|---|---|
| `DateKey` | int | Surrogate key in `yyyymmdd` form (e.g., `20240115`). Joins to `sales_fact.DateKey`. |
| `Date` | date | Calendar date (`yyyy-mm-dd`). |
| `Day` | int | Day of month (1–31). |
| `Month` | int | Month number (1–12). |
| `MonthName` | string | Full month name (e.g., `January`). |
| `Quarter` | string | Calendar quarter (`Q1`–`Q4`). |
| `Year` | int | Calendar year. |
| `DayOfWeek` | int | 1 = Monday … 7 = Sunday. |
| `DayName` | string | Full day name (e.g., `Monday`). |
| `IsWeekend` | bool | `TRUE` for Saturday/Sunday. |
| `FiscalYear` | int | Fiscal year (fiscal year starts in July). |
| `FiscalQuarter` | string | Fiscal quarter (`FQ1`–`FQ4`). |

## `sales_fact.csv`

2,000 sales transaction rows for the 2024 period.

| Column | Type | Description |
|---|---|---|
| `SalesKey` | int | Primary key, one per transaction. |
| `DateKey` | int | Foreign key to `date_dimension.DateKey`. |
| `ProductKey` | int | Product identifier (101–106). |
| `ProductName` | string | Product display name. |
| `CustomerKey` | int | Customer identifier (5000–5199). |
| `Region` | string | Sales region — **intentionally inconsistent** casing/spacing (e.g., `EMEA`, `emea `). |
| `Channel` | string | Sales channel (`Direct`, `Partner`, `Marketplace`). |
| `Status` | string | `Completed` or `Cancelled`. |
| `Quantity` | int | Units sold. |
| `UnitPrice` | decimal | List price per unit. |
| `DiscountAmount` | decimal | Discount applied to the transaction. |
| `GrossSalesAmount` | decimal | `Quantity × UnitPrice` before discount. |

> **Note for the transformation module:** The `Region` column has mixed casing and stray whitespace, the `Status` column contains `Cancelled` rows, and there is no net-sales column. In **Module 02** you will use **Dataflow Gen2** to clean `Region`, filter out `Cancelled` rows, and add a calculated `NetSalesAmount = GrossSalesAmount − DiscountAmount`. This is deliberate so you get realistic, hands-on data-cleaning practice.

## Regenerating the data

The files are produced by [`scripts/generate_sample_data.py`](../scripts/generate_sample_data.py):

```bash
python scripts/generate_sample_data.py
```

The script uses a fixed random seed, so it always produces the same data.
