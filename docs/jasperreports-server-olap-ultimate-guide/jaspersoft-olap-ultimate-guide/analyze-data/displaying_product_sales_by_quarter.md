---
title: "Displaying Product Sales by Quarter"
---

# Displaying Product Sales by Quarter

Jaspersoft OLAP  is well suited to comparing numeric data across a period of time or by product category. That is how to answer the example question about snack food sales.

**To open the sample OLAP view**

1. Click **View > Repository** to display the Repository panel.
2. In the Folders panel, expand the folder **Organization >** **Analysis Components >**  **Analysis Views**.

A list of OLAP views appears in the Repository panel.

3. Double-click to open **Foodmart Sample Analysis View**.

The default navigation table appears along with the Jaspersoft OLAP tool bar.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-foodmart-default_391x266.png)
  <figcaption markdown="span">*Figure 6:* FoodMart Sample OLAP View</figcaption>
</figure>

**To find the quarterly sales dollar amount in 2012 for stores in California**

1. Click the **Change Data Cube** tool bar button: ![](../../assets/content/resources/images/ja-pro-change-data-cube.png).

The Change Data Cube dialog appears.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-tools-ChangeDataCube-Cubetools_406x423.png)
  <figcaption markdown="span">*Figure 7:* Change Data Cube</figcaption>
</figure>

The Change Data Cute dialog includes the following sections:

    - Columns
    - Rows
    - Filters
2. Next to the Time filter, click the **Move to Columns** icon ![](../../assets/content/resources/images/ja-table-move-to-column.png) to make Time a column.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-tools-ChangeDataCube-Cubetools-TimeColumn_223x339.png)
  <figcaption markdown="span">*Figure 8:* Adding a Time Column</figcaption>
</figure>

3. In the Columns section, click **Time** to open a tree displaying the dimension members.
4. Expand Time by clicking ![](../../assets/content/resources/images/ja-table-expand-red.png) next to it, and select **2012**.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-tools-ChangeDataCube-Cubetools-Time2012filter_181x141.png)
  <figcaption markdown="span">*Figure 9:* Defining the Time Filter</figcaption>
</figure>

5. Click **OK** to close the tree and return to the Change Data Cube dialog.

!!! note "Note"

    Changes you make in the Change Data Cube dialog are not applied to the view until you click **OK** again to close the dialog. Thus, while the Change Data Cube dialog is open, the view will not match your selections in the dialog.

6. In the Change Data Cube dialog, click **Store** in the Filter list to change the filter.

The Store filter appears.

7. Expand **All Stores** by clicking ![](../../assets/content/resources/images/ja-table-expand-red.png) next to it, then expand **USA**, and select **CA**.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-tools-ChangeDataCube-Cubetools-StoreCAfilter_403x291.png)
  <figcaption markdown="span">*Figure 10:* Defining the Store Filter</figcaption>
</figure>

8. Click **OK** to close the tree and return to the Change Data Cube dialog.
9. Click **Measures** and clear the checkboxes next to Unit Sales and Store Cost to remove them.
10. Click **OK** to accept the selections and close the Measures list, then click **OK** again to close the dialog.

Jaspersoft OLAP updates the view to match your selections. It is now filtered to show only the sales data for stores in California.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-foodmart-ca-2012-without-drill.png)
  <figcaption markdown="span">*Figure 11:* 2012 Store Sales Volume for Snacks at California Stores</figcaption>
</figure>

11. Ensure that the Zoom on Drill is active by checking whether its icon is pressed:
    - When **Zoom on Drill** is active, its tool bar button looks like this ![](../../assets/content/resources/images/ja-pro-zoom-on-drill-active.png).
    - When **Zoom on Drill** is not active, its tool bar button looks like this ![](../../assets/content/resources/images/ja-pro-zoom-on-drill.png). Click it to enable zooming when you click a dimension member.

Now, when the cursor hovers over a dimension member, it changes to ![](../../assets/content/resources/images/ja-table-zoomSelector.png).

12. Click **2012** to zoom into 2012 data.
13. Click ALL PRODUCTS, Food, and Snack Foods to zoom into this data.
14. Click the **Edit Display Options** tool bar button ![](../../assets/content/resources/images/ja-pro-editdisplayoptions.png), click the **Show all parent Columns** checkbox to clear it, and click **OK**.

The following navigation table appears:

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-analysisview-foodmart-mondrian-CA_472x142.png)
  <figcaption markdown="span">*Figure 12:* 2012 Quarterly Store Sales Volume for Snacks at California Stores</figcaption>
</figure>

This view now shows the total sales for snack food in stores in California for 2012, broken down by quarter.

The following sections build on this example.
