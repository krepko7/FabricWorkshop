# Module 07 — (Optional) Build a Power BI Report with Copilot

⏱️ **Estimated time:** 30 minutes
🎯 **Goal:** Visualize the star schema in a **Power BI** report and let **Copilot** build it for you.

> 🧠 **Concept:** Power BI is the reporting experience built into Fabric. Because you already created the **`Contoso Sales Model`** semantic model (with relationships and measures) in [Module 03](03-semantic-model.md), reports are fast to build — and **Copilot** can generate an entire report page from a natural‑language prompt.

> ⚠️ **Copilot prerequisites:** Copilot requires a **paid F SKU (F2+ / your F8)** or Power BI Premium capacity, and your admin must **enable Copilot** in tenant settings. If Copilot isn't available, you can still complete the manual steps in Part 2.

---

## Part 1 — Use Copilot to create the report

### Steps

1. In your **`Contoso ISV Analytics`** workspace, open the **`Contoso Sales Model`** semantic model.
2. Select **Create report** ▸ **Auto‑create** *or* open a **blank report** and select the **Copilot** button on the ribbon.
3. In the **Copilot** pane, try a prompt such as:
   > *"Create a sales overview page. Show Total Net Sales by month as a line chart, Total Net Sales by Region as a bar chart, a card for Order Count, and a card for Total Net Sales. Add a slicer for Channel."*
4. Copilot proposes a report page. Review it, then **Keep** / **Edit** the visuals it created.
5. Ask follow‑ups to refine, e.g.:
   > *"Add a table of the top 10 products by Total Net Sales."*
   > *"Add a Net Sales YTD card."*
6. **Save** the report as **`Contoso Sales Overview`**.

> 💡 Copilot works best when your model has **clear names** and **measures** — which is exactly why Module 03 matters. You can also ask Copilot to **summarize** the data or **suggest** content.

### Learn more

- [Copilot in Fabric overview](https://learn.microsoft.com/fabric/get-started/copilot-fabric-overview)
- [Create a report with Copilot (Power BI)](https://learn.microsoft.com/power-bi/create-reports/copilot-create-report-service)
- [Copilot for Power BI](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction)
- [Enable Copilot (admin)](https://learn.microsoft.com/fabric/admin/service-admin-portal-copilot)

---

## Part 2 — Build (or refine) the report manually

Even with Copilot, knowing the manual flow is valuable.

### Steps

1. From the semantic model, select **Create report ▸ Start from scratch**.
2. Build these visuals using the **Data** pane (fields from `dim_date` and `fact_sales_clean`):
   - **Line chart** — Axis: `dim_date[MonthName]` (or `Date`), Values: `[Total Net Sales]`.
   - **Clustered bar chart** — Axis: `fact_sales_clean[Region]`, Values: `[Total Net Sales]`.
   - **Cards** — `[Order Count]`, `[Total Net Sales]`, `[Net Sales YTD]`.
   - **Table** — `fact_sales_clean[ProductName]` with `[Total Net Sales]` (sort descending; filter Top 10).
   - **Slicer** — `fact_sales_clean[Channel]`.
3. Format titles and number formats, then **Save**.

### Verify

- The report renders with interactive visuals; selecting a Channel slicer value cross‑filters the page.
- Monthly net sales trend and per‑region comparison are visible.

### Learn more

- [Create reports in the Power BI service](https://learn.microsoft.com/power-bi/create-reports/)
- [Visualization types in Power BI](https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-types-for-reports-and-q-and-a)
- [Design a report (best practices)](https://learn.microsoft.com/power-bi/create-reports/desktop-report-view)

---

## ✅ Module 07 checklist

- [ ] (If available) Generated a report page with **Copilot**.
- [ ] Built/refined visuals on the star schema.
- [ ] Saved **`Contoso Sales Overview`**.

➡️ Next: **[Module 08 — Summary »](08-summary.md)**
