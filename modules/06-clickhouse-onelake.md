# Module 06 — Connect ClickHouse Cloud to Fabric OneLake

⏱️ **Estimated time:** 30 minutes
🎯 **Goal:** Query your Fabric **OneLake** tables from **ClickHouse Cloud** using ClickHouse's **"Connect a data catalog"** feature.

> 🧭 **Which tenant am I connecting to?** This module has two valid scenarios. Pick the one that matches you:
> - **A — The ISV queries its own OneLake** (the path this module walks through): connect ClickHouse to the **ISV** tenant/workspace/Lakehouse (`ContosoSalesLH`) using an **ISV‑side** service principal.
> - **B — A customer queries data shared with them:** the customer first **accepts the external data share** from [Module 05](05-external-data-shares.md) into a Lakehouse in **their own** tenant. They then connect ClickHouse to **their** tenant/workspace/Lakehouse (the one holding the shortcut) using a service principal **in their tenant**. The IDs and credentials below come from the **customer's** tenant, not the ISV's.

> 🧠 **Why this works:** Fabric stores Lakehouse tables in open formats in **OneLake**, and can expose them as **Iceberg** tables. ClickHouse can read open table formats and connects to external **data catalogs** — including a dedicated **Microsoft OneLake (Fabric)** catalog — via its `DataLakeCatalog` database engine and the **Data sources ▸ Connect a data catalog** experience in the ClickHouse Cloud console. We'll point ClickHouse Cloud at OneLake using `catalog_type = 'onelake'`.

> ⚠️ **Heads‑up — evolving feature:** ClickHouse's OneLake catalog is a **beta** feature, and OneLake's Iceberg surface is **preview**. Exact field names may differ from what's shown here. Always cross‑check the two "Learn more" sections, and prefer the path your current ClickHouse Cloud console offers.

> 📌 **Iceberg requirement:** ClickHouse reads OneLake tables through **Iceberg**. Fabric exposes a Delta table to Iceberg clients only when the table has **Iceberg/UniForm metadata** enabled. Make sure the tables you want to query (`fact_sales_clean`, `dim_date`) are **Iceberg‑enabled in OneLake** — see [Use Iceberg tables with OneLake](https://learn.microsoft.com/fabric/onelake/onelake-iceberg-tables). Only Iceberg‑enabled tables appear in ClickHouse.

---

## Architecture at a glance

```
  Fabric Lakehouse (Delta tables in OneLake)
        │   exposed via open table format (Delta / Iceberg) + catalog endpoint
        ▼
  Catalog endpoint (Iceberg REST / OneLake)  ── authenticated by ──►  Entra service principal
        ▼
  ClickHouse Cloud ▸ Data sources ▸ "Connect a data catalog"
        ▼
  Query OneLake tables from ClickHouse SQL (no data copy)
```

---

## Part 1 — Prepare the Fabric / OneLake side

1. **Identify the data** to expose — the curated **`fact_sales_clean`** and **`dim_date`** tables in **`ContosoSalesLH`**.
2. **Collect the values ClickHouse needs.** ClickHouse's OneLake catalog requires five things:
   | Value | Where to find it |
   |---|---|
   | **Tenant ID** (your Entra directory ID) | Azure portal ▸ **Microsoft Entra ID ▸ Overview**. |
   | **Application (client) ID** | From the service principal you create in step 3. |
   | **Client secret** | From the service principal you create in step 3. |
   | **Warehouse ID** = your **Workspace ID** | In Fabric, open the workspace ▸ the **GUID in the URL** (`.../groups/<workspace-id>/...`). |
   | **Data item ID** = your **Lakehouse ID** | Open `ContosoSalesLH` ▸ the **GUID in the URL**. *(Use the Lakehouse ID — a Warehouse ID is not supported.)* |
3. **Create a Microsoft Entra service principal** (App registration) that ClickHouse will authenticate as:
   - Azure portal ▸ **Microsoft Entra ID ▸ App registrations ▸ + New registration**. Note the **Application (client) ID** and **Directory (tenant) ID**, then create a **client secret** under **Certificates & secrets**.
4. **Grant the service principal access to the data:**
   - Add the service principal (or a security group it belongs to) to the **`ContosoSalesLH`** Lakehouse with read access, and/or include it in the **`CuratedReadOnly`** OneLake data access role from [Module 04](04-security-onelake.md).
   - Ensure your tenant allows **service principals to use Fabric APIs** (Admin portal ▸ tenant settings).

### Learn more

- [Use Iceberg tables with OneLake](https://learn.microsoft.com/fabric/onelake/onelake-iceberg-tables)
- [OneLake Table APIs — prerequisites (finding the IDs)](https://learn.microsoft.com/fabric/onelake/table-apis/table-apis-overview)
- [OneLake catalog overview](https://learn.microsoft.com/fabric/governance/onelake-catalog-overview)
- [Service principal support in Fabric](https://learn.microsoft.com/fabric/admin/metadata-scanning-enable-read-only-apis) · [Create an Entra app/service principal](https://learn.microsoft.com/entra/identity-platform/quickstart-register-app)

---

## Part 2 — Connect from the ClickHouse Cloud console

> You need a **ClickHouse Cloud** account and a running **service**. Sign up at <https://clickhouse.com/cloud> if needed.

### Steps (UI — "Connect a data catalog")

1. Sign in to the **ClickHouse Cloud console** and open your **service**.
2. In the left navigation, go to **Data sources** ▸ **Connect a data catalog** (a.k.a. *Add data source ▸ Data catalog*).
3. Choose **Microsoft OneLake (Fabric)** as the catalog type.
4. Provide the connection details:
   | Field | Value |
   |---|---|
   | **Catalog endpoint** | `https://onelake.table.fabric.microsoft.com/iceberg` |
   | **Warehouse** | `<workspace-id>/<lakehouse-id>` |
   | **Tenant ID** | Your Entra tenant ID |
   | **Client ID / Client secret** | The service principal from Part 1 |
5. **Test / Save** the connection. On success, ClickHouse imports the catalog as a database.

### Steps (SQL — `DataLakeCatalog` engine)

You can also create the connection with SQL. This is the **OneLake‑specific** form (replace the placeholders with the values you gathered in Part 1):

```sql
-- Beta feature: enable Iceberg catalog support.
SET allow_database_iceberg = 1;

CREATE DATABASE onelake_contoso
ENGINE = DataLakeCatalog('https://onelake.table.fabric.microsoft.com/iceberg')
SETTINGS
    catalog_type          = 'onelake',
    warehouse             = '<workspace_id>/<lakehouse_id>',   -- workspace ID / Lakehouse ID
    onelake_tenant_id     = '<tenant_id>',
    oauth_server_uri      = 'https://login.microsoftonline.com/<tenant_id>/oauth2/v2.0/token',
    auth_scope            = 'https://storage.azure.com/.default',
    onelake_client_id     = '<client_id>',
    onelake_client_secret = '<client_secret>';
```

> 💡 Only Delta tables that are **Iceberg/UniForm‑enabled** in OneLake show up here. If a table is missing, enable Iceberg on it (see the *Iceberg requirement* note above). ClickHouse requires **backticks** around `namespace.table` names because it supports a single namespace level — e.g., `` onelake_contoso.`Tables.fact_sales_clean` ``.

### Verify

```sql
SHOW DATABASES;                          -- onelake_contoso appears
SHOW TABLES FROM onelake_contoso;        -- your Iceberg-enabled tables (e.g. fact_sales_clean, dim_date)
SELECT count() FROM onelake_contoso.`fact_sales_clean`;
SELECT Region, sum(NetSalesAmount) AS net
FROM onelake_contoso.`fact_sales_clean`
GROUP BY Region ORDER BY net DESC;
```

You're now querying **Fabric OneLake data directly from ClickHouse** — no data was copied.

### Learn more

- [ClickHouse — Fabric OneLake catalog (exact steps)](https://clickhouse.com/docs/use-cases/data-lake/onelake-catalog)
- [ClickHouse — connecting to a data catalog (overview)](https://clickhouse.com/docs/use-cases/data-lake/getting-started/connecting-catalogs)
- [ClickHouse `DataLakeCatalog` engine](https://clickhouse.com/docs/engines/database-engines/datalakecatalog) · [Iceberg table engine](https://clickhouse.com/docs/engines/table-engines/integrations/iceberg)
- [ClickHouse Cloud documentation](https://clickhouse.com/docs/cloud/overview)

---

## 🔧 Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `401/403` on connect | Service principal lacks access | Add SP to the Lakehouse / OneLake role; check tenant SP settings. |
| No tables listed | Wrong warehouse/catalog name or endpoint | Re‑copy the OneLake/Iceberg endpoint from the table **Properties**. |
| Auth token expired | Short‑lived bearer token in SQL example | Use OAuth **client‑credentials** so ClickHouse refreshes tokens. |
| Feature/flag error | Beta engine not enabled | Run `SET allow_database_iceberg = 1;`, or use the console UI flow. |

---

## ✅ Module 06 checklist

- [ ] Exposed the curated OneLake tables and noted the endpoint/path.
- [ ] Created an **Entra service principal** with read access.
- [ ] Connected **ClickHouse Cloud** via **Connect a data catalog** and queried the OneLake tables.

➡️ Next: **[Module 07 — (Optional) Power BI report with Copilot »](07-powerbi-copilot-optional.md)**
