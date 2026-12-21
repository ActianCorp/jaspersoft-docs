---
title: "Creating a Table"
---

# <a id="jss-user_tables_938618886_1023933"></a>Creating a Table

**To create a table**

- To autosize your table, drag the Table element ![](../assets/content/resources/images/table-element.png) from the Elements palette into any band of the report.
- To set the size of the table manually when you insert it, click the Table element ![](../assets/content/resources/images/table-element.png), but do not drag. The cursor changes ![](../assets/content/resources/images/jss-icon-loaded-palette-element.png) to show that an element is selected. Click and drag in the report editing area to size and place the element. When you size the table when you first insert it, the columns fill the whole table.

Once you have placed your table in your report, use the **Table Wizard** to choose a new or existing dataset for your table.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-new.png)
  <figcaption markdown="span">*Figure 190:* Table Wizard - New Table</figcaption>
</figure>

**To create a new dataset for your table**

1. Select **Create a Table from a new dataset** and click **Next**. The **Dataset** window is displayed.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-dataset.png)
  <figcaption markdown="span">*Figure 191:* Table Wizard - Dataset</figcaption>
</figure>

2. Name your dataset and select your option: **Create new dataset from a connection or data source** or **Create an empty dataset**. For this example, choose the first option and click **Next**. You are prompted to select a data source and design query.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-dataset-datasource.png)
  <figcaption markdown="span">*Figure 192:* Table Wizard - Dataset Datasource</figcaption>
</figure>

3. Select a data source and enter an SQL query such as: `select * from orders` and click **Next**. You are prompted to select dataset fields.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-dataset-fields.png)
  <figcaption markdown="span">*Figure 193:* Table Wizard - Dataset Fields</figcaption>
</figure>

4. Select the fields that you want in your table and add them to the **Fields** list on the right. Then click **Next**. You are prompted to select the fields to group by from among your chosen fields.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-dataset-groupby.png)
  <figcaption markdown="span">*Figure 194:* Table Wizard - Dataset > Group By</figcaption>
</figure>

5. Select one or more fields to group by and move them to the **Fields** list on the right. Click **Next**. You are prompted to select a connection.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-connection.png)
  <figcaption markdown="span">*Figure 195:* Table Wizard - Connection</figcaption>
</figure>

6. Select a data connection option. Your options are:
    - Use the same connection used to fill the master report (the option used in this example)
    - Use another connection (you provide a connection)
    - Use an empty data source
    - Use a JRDatasource expression (you enter a JRDatasource expression)
    - Do not use any data source or connection
7. Click **Next**. You are prompted to choose the fields for produce table columns.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-table-columns.png)
  <figcaption markdown="span">*Figure 196:* Table Wizard - Table Columns</figcaption>
</figure>

8. Select one or more fields to for table columns and move them to the Fields list on the right. Click **Next**. You are prompted to select a layout.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-layout.png)
  <figcaption markdown="span">*Figure 197:* Table Wizard - Layout</figcaption>
</figure>

9. Select the layout for your table, and click **Finish**. The table appears where you dragged the table element in your report.

<figure markdown="span">
  ![](../assets/content/resources/images/table-in-report.png)
  <figcaption markdown="span">*Figure 198:* Report Containing a Table</figcaption>
</figure>

**To use an existing dataset when creating a table**

Creating a table using an existing dataset is largely the same as creating a table using a new dataset.

1. In the **Dataset** window of the **Table Wizard**, select **Create a Table using an existing dataset**.
2. Select a dataset from the drop-down.

<figure markdown="span">
  ![](../assets/content/resources/images/table-wizard-dataset-existing.png)
  <figcaption markdown="span">*Figure 199:* Table Wizard - Dataset</figcaption>
</figure>

3. Click **Next**. You are prompted to select the connection.

From this point, the steps are the same as creating a table using a new dataset.
