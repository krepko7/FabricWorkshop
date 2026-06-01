# Module 02 — Ingest Data to Your Lakehouse

⏱️ **Estimated time:** 45–60 minutes
🎯 **Goal:** Get the sample star schema into your Lakehouse as Delta tables, transform it, and learn multiple ingestion patterns.

This module has four parts, each teaching a different Fabric ingestion technique:

1. **Upload** the two sample CSV files to the Lakehouse **Files** area.
2. **Convert** the CSVs to **Delta tables** (load to tables).
3. Use **Dataflow Gen2** to **transform** the fact table.
4. Use a **Copy job** to copy the files into the Lakehouse.

> 📁 **The sample files** are in [`/data`](../data/) of this repo:
> - [`date_dimension.csv`](../data/date_dimension.csv)
> - [`sales_fact.csv`](../data/sales_fact.csv)
>
> Download them to your computer first (in GitHub, open the file ▸ **Download raw file**). See [`data/README.md`](../data/README.md) for the schema.

---

## Part 1 — Upload the CSV files to the Lakehouse

### Steps

1. Open your **`ContosoSalesLH`** Lakehouse (from Module 01).
2. In the **Lakehouse explorer**, hover over the **Files** folder ▸ select the **…** (More options) ▸ **New subfolder**. Name it **`raw`**.
3. Hover over the new **`raw`** folder ▸ **…** ▸ **Upload** ▸ **Upload files**.
4. Browse to the two CSV files you downloaded and upload both.
5. Select the **`raw`** folder — you should now see `date_dimension.csv` and `sales_fact.csv`.

### Verify

- Both CSV files appear under **Files/raw**. Click one to preview its contents.

### Learn more

- [Get data into the Lakehouse](https://learn.microsoft.com/fabric/data-engineering/load-data-lakehouse)
- [Options to get data into the Fabric Lakehouse](https://learn.microsoft.com/fabric/data-engineering/load-data-lakehouse#load-data-into-the-lakehouse)

---

## Part 2 — Convert the CSVs to Delta tables

Delta is the open table format Fabric uses for managed tables. Converting CSV → Delta makes the data queryable with SQL, usable in semantic models, and far faster.

### Steps (Load to Tables — no code)

1. Under **Files/raw**, hover over **`date_dimension.csv`** ▸ **…** ▸ **Load to Tables** ▸ **New table**.
2. In the dialog:
   - **Table name:** `dim_date`
   - Confirm **Header row** is detected (first row as column names).
   - Select **Load**.
3. Repeat for **`sales_fact.csv`**, naming the table **`fact_sales`**.
4. Expand the **Tables** section in the explorer. You should now see **`dim_date`** and **`fact_sales`** with a Delta (triangle) icon.

> 🧠 **Tip:** If a numeric or date column is imported as text, you can fix data types during the **Dataflow Gen2** step in Part 3, or by reloading. For this dataset the defaults work well.

### Verify

- Selecting **`fact_sales`** shows a data preview grid with all columns.
- Open the Lakehouse **SQL analytics endpoint** (top‑right mode switcher ▸ **SQL analytics endpoint**) and run:
  ```sql
  SELECT TOP 10 * FROM fact_sales;
  SELECT COUNT(*) AS rows_loaded FROM fact_sales;   -- expect 2000
  ```

### Learn more

- [Load data to a Delta table (Load to Tables)](https://learn.microsoft.com/fabric/data-engineering/load-to-tables)
- [What is Delta Lake?](https://learn.microsoft.com/azure/databricks/delta/) · [Delta tables in Fabric](https://learn.microsoft.com/fabric/data-engineering/lakehouse-and-delta-tables)

---

## Part 3 — Transform the fact table with Dataflow Gen2

**Dataflow Gen2** uses **Power Query** (the same friendly, visual transformation engine as Power BI/Excel) to clean and reshape data with no code. We'll clean the **`fact_sales`** data.

We will make three transformations:
1. **Clean `Region`** — trim whitespace and standardize casing (e.g., `emea ` → `EMEA`).
2. **Filter out** rows where **`Status` = `Cancelled`**.
3. **Add** a calculated column **`NetSalesAmount` = `GrossSalesAmount` − `DiscountAmount`**.

### Steps

1. In your **workspace**, select **+ New item** ▸ **Dataflow Gen2** (under *Data Factory*). Name it **`Transform Sales`**.
2. In the Power Query editor, select **Get data** ▸ **More…** ▸ search **Lakehouse** ▸ **Connect**.
3. Navigate to your workspace ▸ **`ContosoSalesLH`** ▸ **Tables** ▸ select **`fact_sales`** ▸ **Create**.
4. **Clean `Region`:**
   - Select the **`Region`** column header.
   - On the **Transform** ribbon ▸ **Format** ▸ **Trim** (removes stray spaces), then **Format** ▸ **UPPERCASE**. This standardizes values to `EMEA`, `APAC`, `LATAM`, `NORTH AMERICA`.
   - *(Optional)* Use **Replace values** for a friendlier label, e.g., replace `NORTH AMERICA` → `North America`. **If you do this, keep the same spelling in the Module 04 row‑level‑security example.** This workshop assumes UPPERCASE region codes (`EMEA`, `APAC`, `LATAM`).
5. **Filter out Cancelled rows:**
   - Select the **`Status`** column drop‑down filter ▸ uncheck **`Cancelled`** ▸ **OK** (this generates a *Filtered rows* step keeping only `Completed`).
6. **Add `NetSalesAmount`:**
   - **Add column** ribbon ▸ **Custom column**.
   - **New column name:** `NetSalesAmount`
   - **Formula:** `[GrossSalesAmount] - [DiscountAmount]`
   - Set its **data type** to **Decimal number**.
7. **Set the output destination:**
   - At the bottom‑right, in **Data destination**, select **Lakehouse**.
   - Choose **`ContosoSalesLH`**, set the **new table name** to **`fact_sales_clean`**, and pick **Replace** update method.
8. Select **Publish**. The dataflow runs (refreshes) and writes the result to your Lakehouse.

### Verify

- After the refresh succeeds, open **`ContosoSalesLH`** ▸ **Tables** ▸ confirm **`fact_sales_clean`** exists.
- In the SQL analytics endpoint:
  ```sql
  SELECT COUNT(*) AS completed_rows FROM fact_sales_clean;          -- fewer than 2000 (Cancelled removed)
  SELECT DISTINCT Region FROM fact_sales_clean ORDER BY Region;     -- clean, consistent values
  SELECT TOP 5 GrossSalesAmount, DiscountAmount, NetSalesAmount FROM fact_sales_clean;
  ```

### Learn more

- [Create your first Dataflow Gen2](https://learn.microsoft.com/fabric/data-factory/create-first-dataflow-gen2)
- [Dataflow Gen2 overview](https://learn.microsoft.com/fabric/data-factory/dataflows-gen2-overview)
- [Add a data destination to a dataflow](https://learn.microsoft.com/fabric/data-factory/dataflow-gen2-data-destinations-and-managed-settings)
- [Power Query — transform data](https://learn.microsoft.com/power-query/power-query-what-is-power-query)

---

## Part 4 — Copy the files into the Lakehouse with a Copy job

A **Copy job** is the simplest way to move data from a source to a destination in Fabric — great for repeatable, scheduled ingestion. Here we'll demonstrate it by copying the two CSVs into a Lakehouse folder (in real life the source could be Azure Blob, S3, a database, etc.).

### Steps

1. In your **workspace**, select **+ New item** ▸ **Copy job** (under *Data Factory*). Name it **`Copy Sample Files`**.
2. **Choose data source:** for a quick demo, choose **Lakehouse** ▸ **`ContosoSalesLH`** ▸ **Files/raw**, and select both CSV files.
   - 💡 In a real ISV scenario you would instead pick **Azure Blob Storage**, **Amazon S3**, **Azure SQL Database**, etc. and provide a connection. The steps after this are the same.
3. **Choose data destination:** select **Lakehouse** ▸ **`ContosoSalesLH`** ▸ **Files**, and set a destination folder such as **`copied`**.
4. **Choose copy mode:** select **Full copy** (copy everything each run). *Incremental copy* is available for sources that support it.
5. Review the summary and select **Save + Run**.
6. Watch the **run status**; when it shows **Succeeded**, open **Files/copied** in the Lakehouse to see the copied files.

> 🧠 **Copy job vs. Dataflow vs. Load to Tables:**
> - **Load to Tables** — quick one‑off CSV → Delta conversion.
> - **Dataflow Gen2** — visual, no‑code **transformations** (clean/shape/merge).
> - **Copy job** — efficient, schedulable **movement** of data (often from external systems) with minimal transformation.

### Verify

- The Copy job run shows **Succeeded** with rows/files copied.
- **Files/copied** contains `date_dimension.csv` and `sales_fact.csv`.

### Learn more

- [What is the Copy job in Data Factory?](https://learn.microsoft.com/fabric/data-factory/what-is-copy-job)
- [Learn how to create a Copy job](https://learn.microsoft.com/fabric/data-factory/create-copy-job)
- [Decide which Fabric data movement option to use](https://learn.microsoft.com/fabric/get-started/decision-guide-pipeline-dataflow-spark)

---

## ✅ Module 02 checklist

- [ ] Uploaded both CSVs to **Files/raw**.
- [ ] Loaded **`dim_date`** and **`fact_sales`** Delta tables.
- [ ] Built the **`Transform Sales`** Dataflow Gen2 producing **`fact_sales_clean`**.
- [ ] Ran the **`Copy Sample Files`** Copy job.

➡️ Next: **[Module 03 — Build a semantic model »](03-semantic-model.md)**
