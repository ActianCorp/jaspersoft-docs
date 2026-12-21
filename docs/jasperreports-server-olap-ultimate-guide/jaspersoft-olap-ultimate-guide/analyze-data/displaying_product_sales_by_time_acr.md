---
title: "Displaying Product Sales by Time Across Store Locations"
---

# Displaying Product Sales by Time Across Store Locations

We can also analyze multiple numeric values across time. Suppose we want to compare the quarterly snack foods sales dollar amount among the West Coast states.

In the following example, we’ll use the Foodmart Sample Analysis View.

**To compare quarterly snack foods sales dollar amounts among the West Coast states**

1. Click **View > Repository**  to display the Repository panel.
2. In the Folders panel, expand the folder **Organization >** **Analysis Components >** **Analysis Views**.

A list of OLAP views appears in the Repository panel

3. Click **Foodmart Sample Analysis View** to open it.
4. Click ![](../../assets/content/resources/images/ja-pro-change-data-cube.png).

For details about using cube dimensions, see [Columns, Rows, and Filters](cube_configuration.md#ColumnsRowsFilters).

5. Click the **Move to Rows** icon ![](../../assets/content/resources/images/ja-table-move-to-row_12x12.png) next to the **Store** filter to create a row, then expand the Store row and select **All Stores > USA**. Click **OK**.
6. Click the filter icon ![](../../assets/content/resources/images/ja-table-filter_17x7.png) next to **Product** in the Rows section, then click it and expand to and select **All Products > Food > Snack Foods**.
7. Click **OK** twice to accept the selections.
8. Click **Zoom on Drill** to activate it. When active, its tool bar button looks like this ![](../../assets/content/resources/images/ja-pro-zoom-on-drill-active.png).
9. Click the **Edit Display Options** tool bar button ![](../../assets/content/resources/images/ja-pro-editdisplayoptions.png), click the **Show all parent Columns** check box to clear it, and click **OK**.
10. In the table, click **USA** to zoom in.

The following navigation table appears.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-foodmart-mondrian-westcoast_271x140.png)
  <figcaption markdown="span">*Figure 13:* 2012 Quarterly Snack Food Sales, Dollar Amount, for West Coast States</figcaption>
</figure>

The view now shows the quarterly snack food sales compared by state.
