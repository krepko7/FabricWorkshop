# Module 05 — External Data Shares for the ISV's Customers

⏱️ **Estimated time:** 25 minutes
🎯 **Goal:** Share curated Lakehouse data **in‑place** with the ISV's customers in **other tenants**, with no data duplication.

> 🧠 **Concept:** **External data sharing** lets you share OneLake tables/folders from your Fabric tenant with users in **other Fabric tenants**. The recipient gets a **shortcut** to your data in **their** OneLake — the data stays in **your** OneLake (no copy), access is **read‑only**, and you can **revoke** it at any time. This is perfect for an ISV that wants to deliver curated data products to each of its customers.

> 🔁 **External data share vs. internal shortcut:** Use an **external data share** when the recipient is in a **different tenant**. For sharing **within your own tenant**, use a regular **OneLake shortcut**.

---

## Part 1 — Admin prerequisite: enable external data sharing

Both the **sharing** tenant and the **receiving** tenant must have the feature enabled by an admin.

### Steps (Fabric admin)

1. Go to **<https://app.fabric.microsoft.com>** ▸ **Settings ▸ Admin portal ▸ Tenant settings**.
2. Find **"External data sharing"**.
3. **Enable** it, and (recommended) restrict **who can create/accept shares** to a specific **security group**.
4. **Apply** (allow up to ~15 minutes).

### Learn more

- [External data sharing overview](https://learn.microsoft.com/fabric/governance/external-data-sharing-overview)
- [Admin: enable external data sharing](https://learn.microsoft.com/fabric/governance/external-data-sharing-overview#enable-external-data-sharing)

---

## Part 2 — Create an external data share (you = the ISV)

### Prerequisites

- The data is in a supported item (**Lakehouse**, Warehouse, KQL DB, mirrored DB). We'll share from **`ContosoSalesLH`**.
- You have **Read** and **Reshare** permissions on the item.
- ✅ Best practice: share only the **specific tables/folders** that this customer is allowed to see (see the *data‑as‑a‑product* note below for why you scope **physically**, not just with provider‑side security).

### Steps

1. Open the **`ContosoSalesLH`** Lakehouse item (in the workspace, or find it in the **OneLake catalog**).
2. Open the item's context menu — hover over **`ContosoSalesLH`** ▸ **…** (More options) ▸ **External data share** (also available by right‑clicking the item in the OneLake catalog).
3. In the **New external data share** panel, **select the folders/tables** to share (e.g., **`Tables/fact_sales_clean`** and **`Tables/dim_date`**), then **Save and continue**.
4. Enter the **recipient's email** (a user in the **customer's** tenant), or choose **Copy link** to send it yourself.
5. Select **Send**. The recipient has **90 days** to accept.

> 🔐 **Security notes:** The recipient receives **read‑only** access via a shortcut; your data never leaves your OneLake. You can **revoke** a share at any time from the item's manage‑shares experience (revoking immediately cuts off the recipient, so coordinate first).

### Learn more

- [Create an external data share](https://learn.microsoft.com/fabric/governance/external-data-sharing-create)
- [Manage external data shares](https://learn.microsoft.com/fabric/governance/external-data-sharing-manage)

---

## Part 3 — Accept the share (the customer's perspective)

So your customers know what to do, here's the recipient flow.

### Steps (recipient, in their own tenant)

1. The recipient opens the **invitation link**.
2. They select a **destination Lakehouse** in **their** workspace to attach the shared data.
3. Fabric creates a **shortcut** to your data in their Lakehouse. They can now query it (read‑only) alongside their own data — for example, joining the ISV's `fact_sales_clean` to their own tables.

### Verify

- As the sharer, the item's **manage external data shares** view lists the share and its status (Pending/Accepted).
- The recipient sees the shared tables as a **shortcut** under **Tables** in their chosen Lakehouse.

### Learn more

- [Accept an external data share](https://learn.microsoft.com/fabric/governance/external-data-sharing-accept)
- [OneLake shortcuts](https://learn.microsoft.com/fabric/onelake/onelake-shortcuts)

---

## 🏢 ISV pattern: data‑as‑a‑product

For an ISV serving **many** customers, the safe pattern is to **physically scope** each customer's data, because once a share is **accepted**, the **recipient tenant** controls who in *their* org can use the shortcut. Provider‑side semantic‑model RLS and OneLake row filters are **not** a reliable boundary across tenants.

- Produce a **per‑customer curated output** — a separate **table, folder, or Lakehouse** that contains **only** that customer's rows (e.g., a Dataflow Gen2 / Copy job that filters `CustomerKey` for each customer).
- Create **one external data share per customer tenant** pointing **only** at that customer's scoped data.
- Do **not** rely on provider‑side RLS or OneLake security alone to keep customers from seeing each other's data after a cross‑tenant share.
- Refresh on a schedule (Dataflow Gen2 / Copy job from [Module 02](02-ingest-data.md)); because shares are **in‑place**, customers always see the latest data without you re‑sending anything.

> 🔁 Use OneLake security ([Module 04](04-security-onelake.md)) to control access **inside your own tenant**; use **physical scoping + one share per customer** to control what each **external** customer can reach.

---

## ✅ Module 05 checklist

- [ ] External data sharing **enabled** in tenant settings.
- [ ] Created an **external data share** of the curated tables.
- [ ] Understand the **accept** flow and the in‑place, read‑only, revocable model.

➡️ Next: **[Module 06 — Connect ClickHouse Cloud to OneLake »](06-clickhouse-onelake.md)**
