---
title: "The Data Source Selection Panel"
---

# The Data Source Selection Panel

The Data Source Selection panel contains a list of available fields in the chosen Topic or Domain. If you are using a Domain, fields may appear in nested sets. Use the arrow beside the set name to expand or collapse a set of fields.

Available fields may be divided into two sections in the panel, **Fields** and **Measures**. You can use the search field in each section to locate a specific field or measure.

To hide this panel, click **&lt;** in the top-left corner. This is helpful when arranging content in a large Ad Hoc view. Click the same icon on the minimized panel to expand it.

The tooltip content for the available Fields and Measures include:

- **Field Path** (for example: Sales > Stores > Regions > City) for Domain-based Ad Hoc
- **Original name** (from the domains)
- **Formula** (for calculated fields and calculated measure only)
- **Description**
- **Data Type** (Possible values are string, number, date, time, timestamp, boolean)
- **Field type** (Field, Measure, Calculated Field, Calculated Measure)
- **Default summary calculation**

For more information on working with fields, see [Using Fields in Tables](adhoc-tables.md#ad_hoc_reports_2012736005_1216579) , [Using Fields and Measures in Charts](adhoc-charts.md#ad_hoc_reports_2012736005_1239233), and [Using Fields in Crosstabs](adhoc-crosstabs-standard.md#ad_hoc_reports_2012736005_1217026).

# The Ad Hoc View Panel

The Ad Hoc View panel provides tools that allow you to control what data is included in a view, and how it is organized.

Along the top of the panel, there is a tool bar and a dropdown menu.

The dropdown menu contains options for displaying a subset of the available data (**Sample Data**), all available data (**Full Data**), or none of the available data (**No Data**) in the view. Using the sample data can make the design process quicker by loading less data. Use the subset for initial design; use the full set for refining layout elements such as column width.

By default, the editor displays only a smaller, sample set of the data in the view. Use the dropdown menu to select **Full Data** to view the full set of data.

!!! note "Note"

    Depending on its configuration, JasperReports Server may load a Topic, Domain, or OLAP connection’s entire result set into memory when you edit the view, or run a report from it. If the data policies and other options that control JasperReports Server’s memory are disabled, ensure that each Topic, Domain, or OLAP connection returns a manageable amount of data, given the environment’s load capacity. Alternately, you can change the server’s configuration

The tool bar at the top of the panel provides access to many functions of the Ad Hoc Editor. The toolbar is described in .

**<a id="ad_hoc_reports_2012736005_1226596"></a>Ad Hoc Editor Tool Bar Icons**

| Icon | Name | Description |
| --- | --- | --- |
| ![](../../assets/content/resources/images/js-AdHoc-SaveReport_20x19.png) | Save | Place the cursor over this icon to open a menu of save options. |
| ![](../../assets/content/resources/images/js-icon-export_21x20.png) | Export | Place the cursor over this icon to open a menu of export options. You can export the Ad Hoc View in the following formats:<br>• PDF Document (.pdf)<br>• Comma Separated Values (.csv)<br>• Microsoft Word (.docx)<br>• Rich Text Format (.rtf)<br>• OpenDocument Text (.odt)<br>• OpenDocument Spreadsheet (.ods)<br>• Microsoft Excel - Paginated (.xlsx)<br>• Microsoft Excel (.xlsx)<br>• Microsoft PowerPoint (.pptx)<br> |
| ![](../../assets/content/resources/images/js-Dashboard-icon-GetEmbedCode_26x26.png) | Get Embed Code | Click to display the Ad Hoc View Embed Code dialog. See [Getting the Embed Code for Visualize.js](adhoc-get-embed-code.md) for more information. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-Undo.png) | Undo | Click this icon to undo the most recent action. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-Redo.png) | Redo | Click this icon to redo the most recently undone action. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-Undo-All.png) | Undo All | Click this icon to revert the view to its state when you last saved. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-Pivot_24x24.png) | Switch Group | Click this icon to change the way groups are displayed. For more information, refer to [Creating a View from a Domain](adhoc-create-view-from-domain.md#ad_hoc_reports_2012736005_1217735).<br>!!! note "Note" Switch Group is not available for New Layout Band. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-SortOrder_25x20.png) | Sort | When working with tables, click this icon to view the current sorting and to select fields for sorting data. For more information, refer to [Sorting Tables](adhoc-tables.md#ad_hoc_reports_2012736005_1216710). |
| ![](../../assets/content/resources/images/js-AdHoc-icon-inputValues.png) | Input Controls | Click this icon to see the input controls applied to this view. For more information, refer to [Using Input Controls](adhoc-input-controls.md#ad_hoc_reports_2012736005_1217517). |
| ![](../../assets/content/resources/images/js-Dashboard-icon-TitleBar-Properties_21x21.png) | Page Options | Place the cursor over this icon to open a menu of page-level options. You can change whether to display the Layout Band. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-viewSQL.png) | View SQL/MDX Query | For more information on viewing SQL queries, see [Viewing the SQL Query](#ad_hoc_reports_2012736005_1238468).<br>For more information on viewing MDX queries, see [Viewing the MDX Query](adhoc-crosstabs-olap-drilling-through.md#ad_hoc_reports_2012736005_1237233). |
| ![](../../assets/content/resources/images/js-icon-column-simple_20x20.png) | Select Visualization Type | Click this icon to select the type of table, chart, or crosstab you want to use in your Ad Hoc view. For information on all the types of visualizations available, see [The Visualization Selector](adhoc-select-chart-type.md#ad_hoc_reports_2012736005_1239355) for more information. |
| ![](../../assets/content/resources/images/js-Close-icon_43x37.png) | Close Ad Hoc View | Click to close the Ad Hoc View and return to the previous screen. |
| ![](../../assets/content/resources/images/print-icon_42x33.png) | Print | Click the Print icon to print the Ad Hoc view. The print dialog opens and then click **Print**. |

## <a id="ad_hoc_reports_2012736005_1238468"></a>Viewing the SQL Query

You may want to look at the SQL query for your view, to verify what data users are hitting. If you have the proper permissions, you can do this in the Ad Hoc Editor with the **View Query** button.

The query is read-only, but can be copied onto a clipboard or other document for review.

**To view the SQL query**

- In the tool bar, click ![](../../assets/content/resources/images/js-AdHoc-icon-viewSQL.png).   
    The View Query window opens, displaying the SQL query.

## Printing Ad Hoc View

You can print an Ad Hoc View and save it to your computer as a PDF.

**To print an Ad Hoc View**

- Hover over the Print button, and select Print.

![](../../assets/content/resources/images/print-adhoc-view.png)

!!! note "Note"

    The available print format is PDF (.pdf) only.
