# Module 00 — Prerequisites

⏱️ **Estimated time:** 30–40 minutes
🎯 **Goal:** Get your tenant and capacity ready so you can use Microsoft Fabric.

In this module you will:

1. **Enable Fabric features** in your tenant.
2. **Create a Fabric F8 capacity** in the Azure portal.
3. **Grant another user** rights to assign Fabric workspaces to the capacity.

> 🧠 **New to the concepts?** A **tenant** is your organization's Microsoft Entra ID directory. A **capacity** is the pool of compute (measured in **Capacity Units / CU**) that powers your Fabric workloads. An **F SKU** is a Fabric capacity you buy through Azure and can pause/resume. **F8** = 8 CUs — a small, inexpensive size that is perfect for a workshop.

---

## Part 1 — Enable Fabric features in your tenant

Fabric is turned on through **tenant settings** in the **Fabric Admin portal**. You must be a **Fabric administrator**, **Power Platform administrator**, or **Global administrator** to do this.

### Steps

1. Go to **<https://app.fabric.microsoft.com>** and sign in.
2. Select the **Settings** gear (top‑right) ▸ **Admin portal**.
   - If you don't see **Admin portal**, your account isn't an admin — ask an administrator to perform this part.
3. In the Admin portal, choose **Tenant settings**.
4. Under **Microsoft Fabric**, find **"Users can create Fabric items"** and set it to **Enabled**.
   - You can enable it for the **entire organization** or scope it to a **specific security group** (recommended for controlled rollouts). For the workshop, enabling it for a security group that contains the attendees is a good practice.
5. Select **Apply**. Changes can take up to **15 minutes** to take effect.

### Verify

- Return to the Fabric home page. The **workload switcher** (bottom‑left) should show Fabric experiences such as **Data Engineering**, **Data Factory**, and **Power BI**.

### Learn more

- [Enable Microsoft Fabric for your organization](https://learn.microsoft.com/fabric/admin/fabric-switch)
- [About tenant settings](https://learn.microsoft.com/fabric/admin/about-tenant-settings)
- [Microsoft Fabric admin overview](https://learn.microsoft.com/fabric/admin/admin-overview)

---

## Part 2 — Create a Fabric F8 capacity in the Azure portal

A paid **F SKU** capacity gives you predictable performance and unlocks features such as **external data sharing** used later in this workshop. You can **pause** it when you're not using it to save money.

> 💰 **Cost tip:** F SKUs bill per hour while **running**. **Pause** the capacity at the end of the day (Azure portal ▸ your capacity ▸ **Pause**) so you aren't charged while idle.

### Prerequisites for this part

- An **Azure subscription**.
- **Contributor** (or higher) on the subscription or a resource group.

### Steps

1. Sign in to the **Azure portal**: **<https://portal.azure.com>**.
2. In the top search bar, type **"Microsoft Fabric"** and select **Microsoft Fabric** (Capacities).
3. Select **+ Create**.
4. On the **Basics** tab, fill in:
   | Field | Value |
   |---|---|
   | **Subscription** | Your subscription |
   | **Resource group** | Create new, e.g., `rg-fabric-workshop` |
   | **Capacity name** | e.g., `fabricworkshopcap` (lowercase, globally unique) |
   | **Region** | A region close to you (note it — keep data residency in mind) |
   | **Size** | **F8** (8 CU) |
   | **Fabric capacity administrator** | Your account (or the person who will manage it) |
5. Select **Review + create**, then **Create**.
6. Wait for **"Your deployment is complete"**, then select **Go to resource**.

### Verify

- On the capacity's **Overview** blade you should see **SKU: F8** and status **Running**.
- In the Fabric **Admin portal ▸ Capacity settings**, the new capacity appears under the **Fabric capacity** tab.

### Learn more

- [Buy a Microsoft Fabric subscription (F SKU)](https://learn.microsoft.com/fabric/enterprise/buy-subscription)
- [Microsoft Fabric capacity concepts & licenses](https://learn.microsoft.com/fabric/enterprise/licenses)
- [Pause and resume your capacity](https://learn.microsoft.com/fabric/enterprise/pause-resume)
- [Scale a capacity](https://learn.microsoft.com/fabric/enterprise/scale-capacity)

---

## Part 3 — Grant another user rights to assign workspaces to the capacity

To let a colleague **assign their workspaces** to your F8 capacity (without making them a full Azure owner), give them **Capacity contributor** permissions. The **recommended, least‑privilege** way is Option A. Use Option B only if they also need to fully manage the capacity.

### Option A — Grant **Contributor permissions** in Fabric Capacity settings *(recommended, least privilege)*

1. Go to the Fabric **Admin portal ▸ Capacity settings ▸ Fabric capacity** tab.
2. Select your **F8** capacity.
3. Open the **Permissions** section and find **Contributor permissions**.
4. Add the **user or security group** who should be allowed to assign workspaces to this capacity, then **Apply**.
   - This lets them assign workspaces **without** giving them full control of the capacity.

### Option B — Add them as a **Capacity admin** in the Azure portal *(broader — only if they must manage the capacity)*

1. In the Azure portal, open your **Microsoft Fabric capacity** resource.
2. In the left menu select **Capacity administrators** (under *Settings*).
3. Select **+ Add**, choose the user (or a security group), and **Save**.
   - Capacity admins can manage the capacity (pause/resume/scale) **and** assign workspaces to it — more power than most users need.

> 🔑 **Why this matters:** A user can only assign a workspace to a capacity if they are a **workspace admin** of that workspace **and** have at least **contributor** rights on the target capacity. Granting contributor rights here lets the ISV team self‑serve their workspace‑to‑capacity assignments.

### Verify

- Have the granted user open a workspace they administer ▸ **Workspace settings ▸ License info ▸ License capacity**, and confirm they can select your **F8** capacity from the list.

### Learn more

- [Manage capacity permissions / contributors](https://learn.microsoft.com/fabric/admin/capacity-settings)
- [Configure and manage a capacity](https://learn.microsoft.com/fabric/admin/capacity-settings)
- [Microsoft Fabric admin roles](https://learn.microsoft.com/fabric/admin/roles)
- [Assign a workspace to a capacity](https://learn.microsoft.com/fabric/admin/portal-workspaces#assign-a-workspace-to-a-capacity)

---

## ✅ Module 00 checklist

- [ ] Fabric is **enabled** in tenant settings.
- [ ] An **F8** capacity is **running** in Azure.
- [ ] Another user has **contributor/admin** rights to assign workspaces to the capacity.

➡️ Next: **[Module 01 — Getting started with Fabric »](01-getting-started.md)**
