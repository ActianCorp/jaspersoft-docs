# The Data Source Selection Panel

The Data Source Selection panel contains a list of available fields in the chosen Topic or Domain. If you are using a Domain, fields may appear in nested sets. Use the arrow beside the set name to expand or collapse a set of fields.

Available fields may be divided into two sections in the panel, **Fields** and **Measures**. You can use the search field in each section to locate a specific field or measure.

To hide this panel, click **&lt;** in the top-left corner. This is helpful when arranging content in a large Ad Hoc view. Click the same icon on the minimized panel to expand it.

For more information on working with fields, see [Using Fields in Tables](../working-with-tables.md), [Using Fields and Measures in Charts](../working-with-charts/index.md), and [Using Fields in Crosstabs](../working-with-standard-crosstabs.md).

## The Ad Hoc View Panel

The Ad Hoc View panel provides tools that allow you to control what data is included in a view, and how it is organized.

Along the top of the panel, there is a tool bar and a dropdown menu.

The dropdown menu contains options for displaying a subset of the available data (**Sample Data**), all available data (**Full Data**), or none of the available data (**No Data**) in the view. Using the sample data can make the design process quicker by loading less data. Use the subset for initial design; use the full set for refining layout elements such as column width.

By default, the editor displays only a smaller, sample set of the data in the view. Use the dropdown menu to select **Full Data** to view the full set of data.

!!! note
    Depending on its configuration, JasperReports Server may load a Topic, Domain, or OLAP connection’s entire result set into memory when you edit the view, or run a report from it. If the data policies and other options that control JasperReports Server’s memory are disabled, ensure that each Topic, Domain, or OLAP connection returns a manageable amount of data, given the environment’s load capacity. Alternately, you can change the server’s configuration

The tool bar at the top of the panel provides access to many functions of the Ad Hoc Editor. The toolbar is described in .

**Ad Hoc Editor Tool Bar Icons**

| Icon | Name | Description |
|---|---|---|
| ![](../../images/js-adhoc-savereport-20x19-de8a5d.png) | Save | Place the cursor over this icon to open a menu of save options. |
| ![](../../images/js-icon-export-21x20-7522d0.png) | Export | Place the cursor over this icon to open a menu of export options. You can export the Ad Hoc View in the following formats:<br>• PDF Document (.pdf)<br>• Comma Separated Values (.csv)<br>• Microsoft Word (.docx)<br>• Rich Text Format (.rtf)<br>• OpenDocument Text (.odt)<br>• OpenDocument Spreadsheet (.ods)<br>• Microsoft Excel - Paginated (.xlsx)<br>• Microsoft Excel (.xlsx)<br>• Microsoft PowerPoint (.pptx)<br> |
| ![](../../images/js-dashboard-icon-getembedcode-26x26-a8c16a.png) | Get Embed Code | Click to display the Ad Hoc View Embed Code dialog. See [Getting the Embed Code for Visualize.js](getting-the-embed-code-for-visualize-js.md) for more information. |
| ![](../../images/js-adhoc-icon-undo-6d56b1.png) | Undo | Click this icon to undo the most recent action. |
| ![](../../images/js-adhoc-icon-redo-f5cdf1.png) | Redo | Click this icon to redo the most recently undone action. |
| ![](../../images/js-adhoc-icon-undo-all-f8edea.png) | Undo All | Click this icon to revert the view to its state when you last saved. |
| ![](../../images/js-adhoc-icon-pivot-24x24-71b79a.png) | Switch Group | Click this icon to change the way groups are displayed. For more information, refer to [Creating a View from a Domain](../creating-a-view-from-a-domain/index.md). |
| ![](../../images/js-adhoc-icon-sortorder-25x20-56544f.png) | Sort | When working with tables, click this icon to view the current sorting and to select fields for sorting data. For more information, refer to [Sorting Tables](../working-with-tables.md). |
| ![](../../images/js-adhoc-icon-inputvalues-d47655.png) | Input Controls | Click this icon to see the input controls applied to this view. For more information, refer to [Using Input Controls](../using-filters-and-input-controls/using-input-controls.md). |
| ![](../../images/js-dashboard-icon-titlebar-properties-21x21-ab3fc5.png) | Page Options | Place the cursor over this icon to open a menu of page-level options. You can change whether to display the Layout Band. |
| ![](../../images/js-adhoc-icon-viewsql-fbf66e.png) | View SQL/MDX Query | For more information on viewing SQL queries, see Viewing the SQL Query.<br>For more information on viewing MDX queries, see [Viewing the MDX Query](../working-with-olap-connection-based-cross/drilling-through-data.md). |
| ![](../../images/js-icon-column-simple-20x20-3aad00.png) | Select Visualization Type | Click this icon to select the type of table, chart, or crosstab you want to use in your Ad Hoc view. For information on all the types of visualizations available, see [The Visualization Selector](the-visualization-selector.md) for more information. |
| ![](../../images/js-close-icon-43x37-fabee4.png) | Close Ad Hoc View | Click to close the Ad Hoc View and return to the previous screen. |

### The Layout Band

Directly beneath the tool bar is the Layout Band. Here there are two fields. These fields have different labels and functions, depending on the type of view you are creating:

- For tables, these fields are **Columns** and **Groups**.
- For charts, these fields are **Columns** and **Rows**.
- For crosstabs, these fields are **Columns** and **Rows**.

You can drag and drop fields and measures into these boxes to populate your view.

### Viewing the SQL Query

You may want to look at the SQL query for your view, to verify what data users are hitting. If you have the proper permissions, you can do this in the Ad Hoc Editor with the **View Query** button.

The query is read-only, but can be copied onto a clipboard or other document for review.

**To view the SQL query**

- In the tool bar, click ![](../../images/js-adhoc-icon-viewsql-fbf66e.png).
    The View Query window opens, displaying the SQL query.
