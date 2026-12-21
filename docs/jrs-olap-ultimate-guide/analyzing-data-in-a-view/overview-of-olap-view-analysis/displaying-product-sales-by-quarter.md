# Displaying Product Sales by Quarter

Jaspersoft OLAP  is well suited to comparing numeric data across a period of time or by product category. That is how to answer the example question about snack food sales.

**To open the sample OLAP view**

1. Click **View &gt; Repository** to display the Repository panel.
2. In the Folders panel, expand the folder **Organization &gt;** **Analysis Components &gt;**  **Analysis Views**.

    A list of OLAP views appears in the Repository panel.
3. Double-click to open **Foodmart Sample Analysis View**.

    The default navigation table appears along with the Jaspersoft OLAP tool bar.

    ![](../../images/ja-ug-foodmart-default-391x266-1e4ade.png)

    *Figure 6: FoodMart Sample OLAP View*

**To find the quarterly sales dollar amount in 2012 for stores in California**

1. Click the **Change Data Cube** tool bar button: ![](../../images/ja-pro-change-data-cube-75c730.png).

    The Change Data Cube dialog appears.

    ![](../../images/ja-ug-analysisview-tools-changedatacube-cubetools-6f42e0.png)

    *Figure 7: Change Data Cube*

    The Change Data Cute dialog includes the following sections:
    - Columns
    - Rows
    - Filters
2. Next to the Time filter, click the **Move to Columns** icon ![](../../images/ja-table-move-to-column-006ee3.png) to make Time a column.

    ![](../../images/ja-ug-analysisview-tools-changedatacube-cubetools-12138e.png)

    *Figure 8: Adding a Time Column*
3. In the Columns section, click **Time** to open a tree displaying the dimension members.
4. Expand Time by clicking ![](../../images/ja-table-expand-red-fe7a95.png) next to it, and select **2012**.

    ![](../../images/ja-ug-analysisview-tools-changedatacube-cubetools-0545c1.png)

    *Figure 9: Defining the Time Filter*
5. Click **OK** to close the tree and return to the Change Data Cube dialog.

    !!! note
        !!! note
            Changes you make in the Change Data Cube dialog are not applied to the view until you click **OK** again to close the dialog. Thus, while the Change Data Cube dialog is open, the view will not match your selections in the dialog.
6. In the Change Data Cube dialog, click **Store** in the Filter list to change the filter.

    The Store filter appears.
7. Expand **All Stores** by clicking ![](../../images/ja-table-expand-red-fe7a95.png) next to it, then expand **USA**, and select **CA**.

    ![](../../images/ja-ug-analysisview-tools-changedatacube-cubetools-149669.png)

    *Figure 10: Defining the Store Filter*
8. Click **OK** to close the tree and return to the Change Data Cube dialog.
9. Click **Measures** and clear the checkboxes next to Unit Sales and Store Cost to remove them.
10. Click **OK** to accept the selections and close the Measures list, then click **OK** again to close the dialog.

    Jaspersoft OLAP updates the view to match your selections. It is now filtered to show only the sales data for stores in California.

    ![](../../images/ja-ug-analysisview-foodmart-ca-2012-without-drill-7c4c2e.png)

    *Figure 11: 2012 Store Sales Volume for Snacks at California Stores*
11. Ensure that the Zoom on Drill is active by checking whether its icon is pressed:
    - When **Zoom on Drill** is active, its tool bar button looks like this ![](../../images/ja-pro-zoom-on-drill-active-e74426.png).
    - When **Zoom on Drill** is not active, its tool bar button looks like this ![](../../images/ja-pro-zoom-on-drill-663d90.png). Click it to enable zooming when you click a dimension member.

        Now, when the cursor hovers over a dimension member, it changes to ![](../../images/ja-table-zoomselector-43f3e1.png).
12. Click **2012** to zoom into 2012 data.
13. Click ALL PRODUCTS, Food, and Snack Foods to zoom into this data.
14. Click the **Edit Display Options** tool bar button ![](../../images/ja-pro-editdisplayoptions-f2f250.png), click the **Show all parent Columns** checkbox to clear it, and click **OK**.

    The following navigation table appears:

    ![](../../images/ja-ug-analysisview-foodmart-mondrian-ca-472x142-e0991f.png)

    *Figure 12: 2012 Quarterly Store Sales Volume for Snacks at California Stores*

This view now shows the total sales for snack food in stores in California for 2012, broken down by quarter.

The following sections build on this example.
