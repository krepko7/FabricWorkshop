# Module 04 — Capacity Access Roles & OneLake Security

⏱️ **Estimated time:** 30 minutes
🎯 **Goal:** Understand the layers of access control in Fabric and apply **OneLake security** to your Lakehouse.

Fabric security works in **layers**. From broadest to most granular:

1. **Tenant & capacity** roles (admins).
2. **Workspace** roles (who can build/edit items).
3. **Item** permissions (sharing a single Lakehouse/model/report).
4. **OneLake data access roles** (row/folder/table‑level data security).

> 🧠 **Mental model:** Workspace roles answer *"what can you do in this workspace?"* OneLake security answers *"which data inside the Lakehouse can you actually read?"* You usually combine them.

---

## Part 1 — Capacity & tenant roles (recap)

| Role | Scope | Can do |
|---|---|---|
| **Fabric administrator** | Tenant | Manage tenant settings, capacities, governance. |
| **Capacity administrator** | A capacity | Manage a capacity, assign workspaces, set contributor permissions (see [Module 00](00-prerequisites.md)). |
| **Capacity contributor** | A capacity | Assign their workspaces to the capacity. |

### Learn more

- [Microsoft Fabric admin roles](https://learn.microsoft.com/fabric/admin/roles)
- [Understand Microsoft Fabric concepts: tenant, capacity, workspace](https://learn.microsoft.com/fabric/enterprise/licenses)

---

## Part 2 — Workspace roles

Every member of a workspace gets one of four roles. Assign the **least privilege** needed.

| Workspace role | Typical use | Highlights |
|---|---|---|
| **Admin** | Workspace owner | Full control, manage access, delete workspace. |
| **Member** | Senior builder | Add others (up to Member), publish, share items. |
| **Contributor** | Developer | Create/edit items; **cannot** manage access. |
| **Viewer** | Consumer | Read/run reports; **cannot** edit. |

### Steps (assign a role)

1. Open the **`Contoso ISV Analytics`** workspace.
2. Top‑right ▸ **Manage access** ▸ **+ Add people or groups**.
3. Enter a user or **security group**, choose a role (e.g., **Viewer** for a read‑only analyst), and **Add**.

> 🧩 **Best practice:** Assign roles to **Microsoft Entra security groups**, not individuals, so access is easy to manage as people join/leave.

### Learn more

- [Roles in workspaces](https://learn.microsoft.com/fabric/fundamentals/roles-workspaces)
- [Give users access to workspaces](https://learn.microsoft.com/fabric/fundamentals/give-access-workspaces)
- [Permission model in Microsoft Fabric](https://learn.microsoft.com/fabric/security/permission-model)

---

## Part 3 — Item‑level sharing

You can share a single item (e.g., just the Lakehouse or just a report) with someone who is **not** in the workspace.

### Steps

1. In the workspace list, hover over **`ContosoSalesLH`** ▸ **…** ▸ **Share**.
2. Add the user, choose which **additional permissions** to grant (e.g., **Read all SQL endpoint data**, **Build reports on the default semantic model**, **Read all Apache Spark**), and **Grant**.

> ⚠️ Granting "Read all…" permissions exposes **all** data in the item. To expose only **part** of the data, use **OneLake data access roles** (Part 4) instead.

### Learn more

- [Share items in Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/share-items)
- [Lakehouse sharing & permissions](https://learn.microsoft.com/fabric/data-engineering/lakehouse-sharing)

---

## Part 4 — OneLake security (data access roles / RBAC)

**OneLake security** lets you define **data access roles** that restrict which **folders and tables** (and, with row‑level security, which **rows**) a user can read — enforced consistently across the SQL endpoint, Spark, and more.

### Scenario

The ISV wants **regional analysts** to see only their region's sales, and a **read‑only data‑sharing role** that exposes only the curated `fact_sales_clean` and `dim_date` tables (not the raw files).

### Steps (create a data access role)

1. Open **`ContosoSalesLH`** ▸ on the toolbar select **Manage OneLake data access (preview)** / **Manage OneLake data access roles**.
   - If prompted, **enable OneLake data access roles** for the item.
2. Select **New role**.
3. Name it **`CuratedReadOnly`**.
4. Under **Select data**, choose **Selected folders/tables** and check **Tables/`dim_date`** and **Tables/`fact_sales_clean`** only (leave `Files` and raw `fact_sales` unchecked).
5. Under **Assign members**, add the users or **security group** who should have this restricted access.
6. **Save** the role.

### Steps (optional — row‑level security by Region)

1. Create another role, e.g., **`EMEA_Analysts`**, granting access to `fact_sales_clean`.
2. Add a **row‑level security (RLS) rule** so members only see `Region = "EMEA"`. (OneLake security supports defining row filters per role; you can also implement RLS in the semantic model with DAX.)
   - ⚠️ This must match how you cleaned `Region` in [Module 02](02-ingest-data.md). This workshop uses **UPPERCASE** region codes, so the filter value is `EMEA` (not `Emea`).

### Verify

> ℹ️ **Test with a genuinely low‑privilege identity.** OneLake data access roles **restrict**, but they can't *reduce* access a user already has through a broader grant. To see the restriction take effect:
> - Use a **test user / security group** that is **not** a workspace **Admin/Member/Contributor** and does **not** have item‑level **"Read all"** permissions on the Lakehouse.
> - For SQL analytics endpoint testing, make sure the endpoint is set to honor **OneLake security / the user's identity** so table‑ and row‑level rules are enforced there too.

- Sign in as (or use **Test as role** / a test account that is) a member of **`CuratedReadOnly`** and confirm they can query `fact_sales_clean` and `dim_date` but **not** the raw `Files` or the un‑cleaned `fact_sales` table.

### Learn more

- [OneLake security overview](https://learn.microsoft.com/fabric/onelake/security/get-started-security)
- [Get started with OneLake data access roles](https://learn.microsoft.com/fabric/onelake/security/get-started-data-access-roles)
- [OneLake data access control model](https://learn.microsoft.com/fabric/onelake/security/data-access-control-model)
- [Row‑level security in OneLake](https://learn.microsoft.com/fabric/onelake/security/row-level-security)
- [Secure data in OneLake (decision guide)](https://learn.microsoft.com/fabric/onelake/security/data-access-control-model)

---

## ✅ Module 04 checklist

- [ ] Understand tenant/capacity, workspace, item, and OneLake layers.
- [ ] Assigned a **workspace role** to a user/group.
- [ ] Created the **`CuratedReadOnly`** OneLake data access role.

➡️ Next: **[Module 05 — External data shares »](05-external-data-shares.md)**
