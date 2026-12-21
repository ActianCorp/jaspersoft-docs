# Editing a Table

## Editing Table Properties

You can edit the following on the Tables tab in the Properties view:

- **Name** – Enter a name for the table. The name appears in the outline view.
- **Fit columns to table element** – Select this to have the columns automatically stretch or shrink to fit the table width.
- **Resize the columns taking the space from the next one** – Select this to configure the table so that resizing a column by moving its border means one column grows wider and the other narrower.

## Editing Table Styles

You can edit the look and feel of a table by choosing elements from the **Table Styles** tab. To create a style, click the new style button ![](../images/create-new-style-button-ac72ff.png). In the Table Wizard Layout window, you can select a style to add to your palette or create a style to save to your palette.

| ![](../images/table-styles-tab-ef999c.png) |
|---|
| *Figure 206: Table Styles Tab* |

To edit a style in the palette, double-click the style and edit it in the Layout window. You can save it either as a new style or with the same name. To edit the table layout in the Design tab, right-click the table and choose **Change Table Style**.

| ![](../images/jss-tables-change-style-ee7af6.png) |
|---|
| *Figure 207: Change Table Style* |

You can also decide which table sections to create. If the dataset for the table contains groups, it can be convenient to select the **Add Group Headers** and **Add Group Footers** checkboxes.

To delete a style, right-click it in the Table Styles tab and choose **Delete Style**.

## Editing Cell Contents

You can edit the content, style, and size of each cell or group of cells in your table.

- To edit table content, double-click your table. The table opens in a separate tab inside the Design tab for your report.

| ![](../images/table-editing-tab-24b803.png) |
|---|
| *Figure 208: Table Editing Tab* |

- To edit the content and style of a cell, click the cell. Switch to the **Properties** view where you can edit location, size, color, style, and print details for the cell.

| ![](../images/jss-crosstabs-cell-with-properties-a250c6.png) |
|---|
| *Figure 209: Cell with Properties View* |

- To edit the size and position of a cell, or copy or delete it, right-click on the cell and select an action from the context menu.

| ![](../images/jss-crosstabs-cell-right-click-menu-ab10a7.png) |
|---|
| *Figure 210: Cell Right-Click Menu* |

- Use Shift-click to select all cells in a row.
- See [Working with Columns](working-with-columns.md) for information about working with columns.

The following figure is the table created in [Creating a Table](creating-a-table.md), after formatting and editing:

| ![](../images/table-formatted-938fd7.png) |
|---|
| *Figure 211: Formatted Table* |

## Editing Table Data

You can edit the dataset used for the table by right-clicking the table and selecting **Dataset and Query** to display the Dataset and Query Dialog.

| ![](../images/dataset-and-query-tablechapter-8c32bf.png) |
|---|
| *Figure 212: Dataset and Query Dialog* |

Here you can set the dataset parameters to filter the data used in the table dynamically.

Suppose, for instance, you have a report that displays order details in a table, you can use a parameter in your SQL query to specify the order ID to filter the order details.

| ![](../images/note-icon-ns-e85f88.png) | !!! note<br>    Unlike charts and crosstabs, a table always requires a subdataset. Tables cannot use the main dataset. |
|---|---|

## Editing Table Source

You can also edit tables using the **Source** tab. In the source, the tags are labeled as follows:

- `Table`: External border of the table.
- `Table_TH`: Table header background color and cell borders.
- `Table_CH`: Table column background.
- `Table_TD`: Detailed cell style. `Table_TD` can be nested to display alternating background color for the detail rows.
