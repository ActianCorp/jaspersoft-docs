# The Report Viewer and Conditional Text

The interactive Report Viewer lets you highlight table values using conditional formatting. This section shows how to use multiple conditions in a table to create a stoplight format based on ranges. To set up this format, you need to use the inheritance feature of conditional formatting. For colored backgrounds, this specifies that when a table cell satisfies multiple conditions, the condition that appears highest in the list of conditions is applied.

**To create the Ad Hoc table for use in the example**

- Select **Create &gt; Ad Hoc View** from the menu. The Data Chooser wizard opens.
2. Click **Domains**, select SuperMart Domain, and click **Choose Data**. The Data Chooser opens to the Select Fields page.
3. In the Source panel, double-click Sales to move it to the Selected Fields panel and click **OK**. The Ad Hoc Editor is displayed with the selected fields.
4. Click ![](../images/js-icon-column-simple-20x20-3aad00.png). The Select Visualization Type window appears.
5. Select ![](../images/js-adhoc-icon-table-20x19-a5ea3f.png) and click **X** in the upper corner of the window to create a table.
6. Double-click the following fields and measures to add them to the Columns area: Product Name, Recyclable Packaging, Store Sales. The Ad Hoc view appears as shown in the following figure.

    ![](../images/js-adhoc-conditionalview-491x225-3592c9.png)

    *Figure 1: Ad Hoc View for Conditional Text*
7. Hover over ![](../images/js-adhoc-savereport-20x20-39be28.png) and select **Save Ad Hoc View and Create Report**. The Save Ad Hoc View dialog opens.
8. Fill in the required fields as follows:
- Data View Name: Conditional Text Example View
    1. Data View Description: Created in Ultimate Guide
    1. Report Name: Conditional Text Example Report
    1. Report Description: Created in Ultimate Guide
9. For Save Location, click **Browse**, select **Public &gt; Samples &gt; Reports**, and click **OK**.
10. Click **Save**. A message confirms that the view was saved.

**To open the report in the viewer**

1. Select **View &gt; Repository**.
2. Navigate to **Public &gt; Samples &gt; Reports** and click Conditional Text Example Report. The report opens in the interactive report viewer.

**To create “stop light” conditional formatting on a numeric column**

1. Click the Store Sales column. The column is highlighted and the column formatting icons appear at the top of the column.
2. Move your mouse over ![](../images/js-icon-columnoptions-a53dd1.png) and select **Formatting...** The Format Columns dialog box appears.
3. Click the **Conditional Formatting** tab. The Conditional Formatting options appear.
4. Click **Add** to create a new condition, and fill in the fields as follows:
    1. Select **Greater than** from the Operator menu.
    1. Enter **8** in the Condition box.
    1. Click ![](../images/js-icon-stylebgunchanged-24x19-d10d6a.png) and pick a green background.
5. Click **Add** to create a second condition, and fill in the fields as follows:
    1. Select **Greater than** from the Operator menu.
    1. Enter **3.5** in the Condition box.
    1. Click ![](../images/js-icon-stylebgunchanged-24x19-d10d6a.png) and pick a yellow background.
6. Click **Add** to create a new condition, and fill in the fields as follows:
    1. Select **Less than or equal to** from the Operator menu.
    1. Enter **3.5** in the Condition box.
    1. Click ![](../images/js-icon-stylebgunchanged-24x19-d10d6a.png) and pick a red background.

        ![](../images/js-reportviewer-conditionalnumeric-495x204-68de0a.png)

        *Figure 2: Conditional Formatting for Numeric Values*
7. Click **OK**. The dialog box closes and your choices are applied. The report appears as shown in the following figure:

    ![](../images/js-reportviewer-conditionalreport-226x177-bfd296.png)

    *Figure 3: Report with Conditional Formatting*

Notice that numbers greater than 8 satisfy the first two conditions; the first condition they satisfy is the one that is applied.
