# Creating a Table

**To create a table**

- To autosize your table, drag the Table element ![](../images/table-element-091770.png) from the Elements palette into any band of the report.
- To set the size of the table manually when you insert it, click the Table element ![](../images/table-element-091770.png), but do not drag. The cursor changes ![](../images/jss-icon-loaded-palette-element-3a3e03.png) to show that an element is selected. Click and drag in the report editing area to size and place the element. When you size the table when you first insert it, the columns fill the whole table.

Once you have placed your table in your report, use the Table Wizard to choose a new or existing dataset for your table.

| ![](../images/table-wizard-new-5c2f53.png) |
|---|
| *Figure 196: Table Wizard - New Table* |

**To create a new dataset for your table**

1. Select **Create a Table from a new dataset** and click **Next**. The Dataset window is displayed.

| ![](../images/table-wizard-dataset-ae1e30.png) |
|---|
| *Figure 197: Table Wizard - Dataset* |

2. Name your dataset and select your option: **Create new dataset from a connection or data source** or **Create an empty dataset**. For this example, choose the first option and click **Next**. You are prompted to select a data source and design query.

| ![](../images/table-wizard-dataset-datasource-376696.png) |
|---|
| *Figure 198: Table Wizard - Dataset Datasource* |

3. Select a data source and enter an SQL query such as: `select * from orders` and click **Next**. You are prompted to select dataset fields.

| ![](../images/table-wizard-dataset-fields-954c08.png) |
|---|
| *Figure 199: Table Wizard - Dataset Fields* |

4. Select the fields that you want in your table and add them to the **Fields** list on the right. Then click **Next**. You are prompted to select the fields to group by from among your chosen fields.

| ![](../images/table-wizard-dataset-groupby-c1ac37.png) |
|---|
| *Figure 200: Table Wizard - Dataset &gt; Group By* |

5. Select one or more fields to group by and move them to the Fields list on the right. Click **Next**. You are prompted to select a connection.

| ![](../images/table-wizard-connection-d32ae6.png) |
|---|
| *Figure 201: Table Wizard - Connection* |

6. Select a data connection option. Your options are:
    - Use the same connection used to fill the master report (the option used in this example)
    - Use another connection (you provide a connection)
    - Use an empty data source
    - Use a JRDatasource expression (you enter a JRDatasource expression)
    - Do not use any data source or connection
7. Click **Next**. You are prompted to choose the fields for produce table columns.

| ![](../images/table-wizard-table-columns-2e01e2.png) |
|---|
| *Figure 202: Table Wizard - Table Columns* |

8. Select one or more fields to for table columns and move them to the Fields list on the right. Click **Next**. You are prompted to select a layout.

| ![](../images/table-wizard-layout-2a1876.png) |
|---|
| *Figure 203: Table Wizard - Layout* |

9. Select the layout for your table, and click **Finish**. The table appears where you dragged the table element in your report.

| ![](../images/table-in-report-3b4c3d.png) |
|---|
| *Figure 204: Report Containing a Table* |

**To use an existing dataset when creating a table**

Creating a table using an existing dataset is largely the same as creating a table using a new dataset.

1. In the Dataset window of the Table Wizard, select **Create a Table using an existing dataset**.
2. Select a dataset from the dropdown.

| ![](../images/table-wizard-dataset-existing-a86a66.png) |
|---|
| *Figure 205: Table Wizard - Dataset* |

3. Click **Next**. You are prompted to select the connection.

From this point, the steps are the same as creating a table using a new dataset.
