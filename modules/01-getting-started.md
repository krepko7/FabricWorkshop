# Module 01 — Getting Started with Fabric

⏱️ **Estimated time:** 20 minutes
🎯 **Goal:** Sign in to Fabric, create your first workspace, and create a Lakehouse.

In this module you will:

1. **Sign in** to Microsoft Fabric for the first time.
2. **Create a workspace** and assign it to your F8 capacity.
3. **Create a Lakehouse** to hold the workshop data.

> 🧠 **Concepts:** A **workspace** is a collaborative container for your Fabric items (lakehouses, notebooks, reports, etc.) and is where you control who can do what. A **Lakehouse** is a Fabric item that combines a data **lake** (files) with a data **warehouse** (tables) — your data is stored in open **Delta/Parquet** format in **OneLake**, Fabric's single, unified data lake.

---

## Part 1 — Sign in to Fabric for the first time

### Steps

1. Open **<https://app.fabric.microsoft.com>** in your browser.
2. Sign in with your **work (Microsoft Entra ID)** account.
3. The first time you sign in, you land on the **Fabric home** page. Take a moment to notice:
   - The **workload switcher** at the **bottom‑left** — this is how you move between experiences (Data Engineering, Data Factory, Power BI, Real‑Time Intelligence, etc.).
   - The **left navigation** (Home, Create, Browse, OneLake, Workspaces).
   - The **Settings** gear at the **top‑right**.

### Verify

- You can see the Fabric home page and the workload switcher shows multiple experiences (confirming Module 00 enablement worked).

### Learn more

- [Get started with the Microsoft Fabric home page](https://learn.microsoft.com/fabric/fundamentals/fabric-home)
- [Find your way around Fabric (navigation)](https://learn.microsoft.com/fabric/fundamentals/fabric-home#navigate-the-fabric-home-page)

---

## Part 2 — Create a workspace

### Steps

1. In the left navigation, select **Workspaces** ▸ **+ New workspace**.
2. Give it a name, e.g., **`Contoso ISV Analytics`**.
3. (Optional) Add a **description** so collaborators know its purpose.
4. Expand **Advanced** and under **License mode** select **Fabric capacity**, then choose your **F8** capacity from Module 00.
   - This is what assigns the workspace to your paid capacity so all Fabric workloads can run.
5. Select **Apply**. Your empty workspace opens.

> 👥 **Add collaborators (optional):** Open **Manage access** (top‑right of the workspace) ▸ **+ Add people or groups** to invite teammates and give them a **workspace role** (Admin, Member, Contributor, Viewer). Roles are covered in detail in [Module 04](04-security-onelake.md).

### Verify

- The workspace opens and, under **Workspace settings ▸ License info**, the **License capacity** shows your **F8** capacity.

### Learn more

- [Create a workspace](https://learn.microsoft.com/fabric/fundamentals/create-workspaces)
- [Workspaces in Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/workspaces)
- [Roles in workspaces](https://learn.microsoft.com/fabric/fundamentals/roles-workspaces)

---

## Part 3 — Create a Lakehouse

### Steps

1. Inside your **`Contoso ISV Analytics`** workspace, select **+ New item** (or **Create**).
2. Search for and select **Lakehouse** (under *Data Engineering*).
3. Name it **`ContosoSalesLH`** and select **Create**.
4. The **Lakehouse explorer** opens. Notice the two top‑level folders:
   - **Tables** — managed **Delta** tables (structured, queryable via SQL).
   - **Files** — unstructured/semi‑structured files (e.g., raw CSVs).

> 🧠 **What just happened?** Fabric created a Lakehouse and three linked items you'll see in the workspace: the **Lakehouse** itself, a **SQL analytics endpoint** (read‑only T‑SQL over your Delta tables), and a **default semantic model**. All of its data lives in **OneLake**.

### Verify

- The Lakehouse explorer shows empty **Tables** and **Files** sections.
- Back in the workspace list you can see three items: `ContosoSalesLH` (Lakehouse), its **SQL analytics endpoint**, and a **default semantic model**.

### Learn more

- [Create a lakehouse](https://learn.microsoft.com/fabric/data-engineering/create-lakehouse)
- [What is a lakehouse?](https://learn.microsoft.com/fabric/data-engineering/lakehouse-overview)
- [OneLake, the OneDrive for data](https://learn.microsoft.com/fabric/onelake/onelake-overview)
- [Lakehouse SQL analytics endpoint](https://learn.microsoft.com/fabric/data-engineering/lakehouse-sql-analytics-endpoint)

---

## ✅ Module 01 checklist

- [ ] Signed in to Fabric.
- [ ] Created the **`Contoso ISV Analytics`** workspace on the **F8** capacity.
- [ ] Created the **`ContosoSalesLH`** Lakehouse.

➡️ Next: **[Module 02 — Ingest data to your Lakehouse »](02-ingest-data.md)**
