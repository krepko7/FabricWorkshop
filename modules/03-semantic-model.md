# Module 03 — Build a Semantic Model for the Star Schema

⏱️ **Estimated time:** 25 minutes
🎯 **Goal:** Turn your Lakehouse tables into a reusable **semantic model** with a relationship and measures.

In this module you will:

1. Understand what a **semantic model** is and why it matters.
2. Create a **custom semantic model** from your Lakehouse star schema.
3. Define the **relationship** between the fact and date tables.
4. Add a few **DAX measures** that report builders (and Copilot) can reuse.

> 🧠 **Concepts:** A **semantic model** (formerly "dataset") is the business‑friendly layer that sits between your raw tables and reports. It holds **relationships**, **measures** (e.g., *Total Net Sales*), formatting, and naming so that everyone reports on the **same trusted definitions**. In Fabric, semantic models built on Lakehouse/Warehouse tables can use **Direct Lake**, which queries the Delta data in OneLake directly — combining import‑like speed with no data duplication.

---

## Part 1 — Create a custom semantic model

Your Lakehouse already has a **default semantic model**, but best practice is to create a **dedicated, curated** model that contains only the tables and measures you want to expose.

### Steps

1. Open your **`ContosoSalesLH`** Lakehouse.
2. In the Lakehouse explorer toolbar, switch the mode (top‑right) to **SQL analytics endpoint**.
3. On the **Reporting** ribbon, select **New semantic model**.
4. In the dialog:
   - **Name:** `Contoso Sales Model`
   - **Workspace:** your `Contoso ISV Analytics` workspace.
   - **Select tables:** check **`dim_date`** and **`fact_sales_clean`** (the cleaned table from Module 02).
   - Select **Confirm**.
5. The **semantic model editor** (model view) opens, showing your two tables as boxes.
   - 💡 If prompted to choose a storage mode, pick **Direct Lake** (specifically **Direct Lake on OneLake** if offered). Direct Lake reads the Delta data in OneLake directly — fast, with no import/refresh and no data duplication.

> ✅ **Quick data‑type check (do this now to avoid errors later):** In the model's data/table view, confirm:
> - `dim_date[DateKey]` and `fact_sales_clean[DateKey]` are the **same whole‑number type** (so the relationship in Part 2 works).
> - `dim_date[Date]` is a **Date** type (so *Mark as date table* and `TOTALYTD` work).
> If a column came in as **Text**, fix its type in the **Dataflow Gen2** ([Module 02](02-ingest-data.md)) and re‑publish, or reload the table.

### Learn more

- [Semantic models in Microsoft Fabric](https://learn.microsoft.com/fabric/data-warehouse/semantic-models)
- [Build a report from a lakehouse (tutorial)](https://learn.microsoft.com/fabric/data-engineering/tutorial-lakehouse-build-report)
- [Direct Lake overview](https://learn.microsoft.com/fabric/get-started/direct-lake-overview)

---

## Part 2 — Define the relationship (the "star")

A star schema works because the fact table joins to each dimension. We'll connect **`fact_sales_clean`** to **`dim_date`** on **`DateKey`**.

### Steps

1. In the **model view**, drag the **`DateKey`** field from **`fact_sales_clean`** and drop it onto the **`DateKey`** field in **`dim_date`**.
2. In the **Create relationship** dialog, confirm:
   - **Cardinality:** **Many to one (\*:1)** — many sales rows per one date.
   - **Cross‑filter direction:** **Single** (from `dim_date` → `fact_sales_clean`).
   - **Make this relationship active:** ✔ checked.
3. Select **Save** (or **Confirm**). A line now connects the two tables.
4. *(Recommended)* Select the **`dim_date`** table ▸ in **Properties**, set **Mark as date table** using the **`Date`** column. This enables time‑intelligence (YTD, prior‑year, etc.).
5. *(Recommended)* **Sort month names in calendar order.** Select the **`dim_date`** table ▸ click the **`MonthName`** column ▸ on the **Column tools** ribbon choose **Sort by column** ▸ **`Month`**. Without this, charts show months alphabetically (April, August, December…) instead of January→December.

### Verify

- A relationship line connects `fact_sales_clean.DateKey` → `dim_date.DateKey` with a **\*** on the fact side and **1** on the date side.

### Learn more

- [Create and manage relationships](https://learn.microsoft.com/power-bi/transform-model/desktop-create-and-manage-relationships)
- [Understand star schema for Power BI / Fabric](https://learn.microsoft.com/power-bi/guidance/star-schema)
- [Set a date table (time intelligence)](https://learn.microsoft.com/power-bi/transform-model/desktop-date-tables)

---

## Part 3 — Add DAX measures

Measures are reusable calculations. Add them once here and every report (and Copilot) can use them.

### Steps

1. In the model editor, select the **`fact_sales_clean`** table ▸ **New measure** (on the ribbon or the table's **…** menu).
2. Enter each measure below (one at a time), then press **Enter** and set a sensible **format** (e.g., currency, whole number) in the Properties pane.

```DAX
Total Net Sales = SUM ( fact_sales_clean[NetSalesAmount] )
```

```DAX
Total Gross Sales = SUM ( fact_sales_clean[GrossSalesAmount] )
```

```DAX
Total Discount = SUM ( fact_sales_clean[DiscountAmount] )
```

```DAX
Order Count = COUNTROWS ( fact_sales_clean )
```

```DAX
Total Units = SUM ( fact_sales_clean[Quantity] )
```

```DAX
-- Requires "Mark as date table" on dim_date (Part 2)
Net Sales YTD =
TOTALYTD ( [Total Net Sales], dim_date[Date] )
```

### Verify

- The measures appear under **`fact_sales_clean`** with a calculator icon.
- Create a quick test visual: in the model's **Reporting** options choose **New report**, drop **`dim_date[MonthName]`** and **`[Total Net Sales]`** onto a table/column chart and confirm numbers display per month.

### Learn more

- [DAX basics](https://learn.microsoft.com/dax/dax-overview)
- [Create measures for data analysis](https://learn.microsoft.com/power-bi/transform-model/desktop-measures)
- [Time intelligence functions (e.g., TOTALYTD)](https://learn.microsoft.com/dax/time-intelligence-functions-dax)

---

## ✅ Module 03 checklist

- [ ] Created the **`Contoso Sales Model`** semantic model.
- [ ] Defined the **\*:1** relationship on **`DateKey`** and marked **`dim_date`** as a date table.
- [ ] Added reusable **DAX measures**.

➡️ Next: **[Module 04 — Capacity access roles & OneLake security »](04-security-onelake.md)**
