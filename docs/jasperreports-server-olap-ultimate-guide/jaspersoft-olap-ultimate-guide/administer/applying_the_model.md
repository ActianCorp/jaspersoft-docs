---
title: "Applying the Model"
---

# <a id="admin_3443774537_1009072"></a>Applying the Model

By following these processes, you define a model that describes your data in terms of dimensional analysis.

## Example Using FoodMart Data

This example is based on the FoodMart sample data that can be installed with JasperReports Server. It illustrates the types of questions that can be answered interactively using Jaspersoft OLAP. Our goal in this section is to answer this question: what type of alcoholic beverage generates the most revenue?

Each step in this example shows the corresponding MDX query so that you can explore the data on your own.

**To analyze the FoodMart view**

1. Begin by looking at a top-level summary of sales for all products. An aggregated view like this lets us dive into the data in any direction of interest. In this example, we look at data for the month of December.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-toplevelsummary_147x72.png)
  <figcaption markdown="span">*Figure 41:* Top-level Summary for December</figcaption>
</figure>

|   |
| --- |
| select {\[Measures\].\[Store Sales\]} ON COLUMNS,<br>Hierarchize({\[Product\].\[All Products\]}) ON ROWS<br>from \[Sales\] |

2. Drill-down is the most basic function in analysis.

To drill-down, click ![](../../assets/content/resources/images/ja-expand-position-nav-table_14x14.jpg) next to the ALL PRODUCTS member. The next level of the PRODUCT hierarchy, **Product Family**, appears.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-drilldown1_222x129.png)
  <figcaption markdown="span">*Figure 42:* Expand All Products</figcaption>
</figure>

|   |
| --- |
| select {\[Measures\].\[Store Sales\]} ON COLUMNS,<br>Hierarchize(Union({\[Product\].\[All Products\]}, \[Product\].\[All Products\].Children)) ON ROWS<br>from \[Sales\]<br>where \[Time\].\[2012\].\[Q4\].\[12\] |

3. Drill down again, this time by zooming on the Drink product family. Use ![](../../assets/content/resources/images/ja-pro-zoom-on-drill.png) on DRINK.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-drilldown2_310x110.png)
  <figcaption markdown="span">*Figure 43:* Zoom on the Drink Product Family</figcaption>
</figure>

|   |
| --- |
| select {\[Measures\].\[Store Sales\]} ON COLUMNS,<br>\[Product\].\[Drink\].Children ON ROWS<br>from \[Sales\]<br>where \[Time\].\[2012\].\[Q4\].\[12\] |

4. By zooming, we could drill down to the lowest level of data in the cube. Let us instead focus our attention by zooming on the ALCOHOLIC BEVERAGES product department, then the BEER AND WINE product category.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-expand1_484x90.png)
  <figcaption markdown="span">*Figure 44:* Expand Beer and Wine Subcategories</figcaption>
</figure>

|   |
| --- |
| select {\[Measures\].\[Store Sales\]} ON COLUMNS,<br>\[Product\].\[Drink\].\[Alcoholic Beverages\].\[Beer and Wine\].Children ON ROWS<br>from \[Sales\]<br>where \[Time\].\[2012\].\[Q4\].\[12\] |

Now we can see that, overall, wine makes up the majority of the dollar amount for this category.

5. Let us see if that finding holds true across different stores. To do so, we add another dimension, which creates a crossjoin. Analytic views make creating a crossjoin easy.
1. Select ![](../../assets/content/resources/images/ja-pro-change-data-cube.png), make STORE a row, and select **All Stores**> USA > CA (for instructions on adding a dimension, refer to [Cube Configuration](../analyze-data/cube_configuration.md#pro_analyze_3246891265_1006308)). Adding the STORE dimension to rows allows you to see the breakdown within the store as well as across different stores with respect to certain products (if we wanted to compare different products across stores, we would make PRODUCTS a row instead of STORES).

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-expand2_541x92.png)
  <figcaption markdown="span">*Figure 45:* Adding the All Stores Dimension</figcaption>
</figure>

|   |
| --- |
| `select {[Measures].[Store Sales]} ON COLUMNS,`<br>`Crossjoin([Product].[Drink].[Alcoholic Beverages].[Beer and Wine].Children, {[Store].[All Stores]}) ON ROWS`<br>`from [Sales]`<br>`where [Time].[2012].[Q4].[12]` |

1. Deselect the ![](../../assets/content/resources/images/ja-pro-zoom-on-drill.png), then use ![](../../assets/content/resources/images/ja-expand-position-2-nav-table_14x14.jpg) to drill down to navigate to intersections of the store and city data. For example, under both the BEER and WINE subcategories, drill-down on ALL STORES, then USA, then CALIFORNIA to examine the data on the California stores. Notice that your are comparing two products across five stores, in an easy-to-understand format. We did this by navigating the data presented by Jaspersoft OLAP without having to design and run a report.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-drilldown3_552x182.png)
  <figcaption markdown="span">*Figure 46:* Stores in California</figcaption>
</figure>

|   |
| --- |
| `select {[Measures].[Store Sales]} ON COLUMNS,`<br>`Crossjoin([Product].[Drink].[Alcoholic Beverages].[Beer and Wine].Children, [Store].[USA].[CA].Children) ON ROWS`<br>`from [Sales]`<br>`where [Time].[2012].[Q4].[12]` |

With Jaspersoft OLAP, the data can be “sliced and diced” in many ways, allowing you to focus the viewer’s attention on the most relevant data. There are usually several ways to view the same data. The previous steps showed some of these ways. We could also make the STORE dimension a column. This might be a good approach when you have many different products to compare. Doing so results in a two-by-five grid, with the single-dimension layout becoming a two-dimension layout.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-storesascolumns_552x123.png)
  <figcaption markdown="span">*Figure 47:* Stores as Columns Instead of Rows</figcaption>
</figure>

|   |
| --- |
| `select Crossjoin({[Measures].[Store Sales]}, [Store].[USA].[CA].Children) ON COLUMNS,`<br>`[Product].[Drink].[Alcoholic Beverages].[Beer and Wine].Children ON ROWS`<br>`from [Sales]`<br>`where [Time].[2012].[Q4].[12]` |

For another example, let us make the table easier to understand by switching the rows and columns. This is called “pivoting”, that is, we are rotating this section of the cube. Pivoting gives us a five-by-two grid of data cells, which is often easier to read online and is better suited to printing on U.S. Letter-sized paper. While the previous example compares product subcategories by store, swapping the columns and rows lets us compare each store’s results by product.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-pivoting_414x217.png)
  <figcaption markdown="span">*Figure 48:* <a id="PivotingView"></a>Pivoting the View</figcaption>
</figure>

|   |
| --- |
| select \[Product\].\[Drink\].\[Alcoholic Beverages\].\[Beer and Wine\].Children ON COLUMNS, Crossjoin({\[Measures\].\[Store Sales\]}, \[Store\].\[USA\].\[CA\].Children) ON ROWS from \[Sales\] where \[Time\].\[2012\].\[Q4\].\[12\] |

We now see that the San Francisco store sold a fraction of the alcoholic beverages that other California stores sold, and that it sold no beer at all. Perhaps this points to supply chain problems.

## Leveraging the Ad Hoc Editor

The model we defined in [Designing the Model](designing_the_model.md#admin_3443774537_1006057) and implemented in [Applying the Model](#admin_3443774537_1009072) can also be leveraged by the Ad Hoc Editor. Select the sample FoodMart Mondrian connection as your data source when you open the editor. Then slice, dice, and drill in the same manner as you have done in Jaspersoft OLAP. The resulting Ad Hoc view can be saved as a report, which in turn can be scheduled for email distribution and incorporated into dashboards. [FoodMart Sales data in an Ad Hoc View](#FMSalesDatainAHView) shows an Ad Hoc view of the same data as shown in the OLAP view in [Pivoting the View](#PivotingView).

<figure markdown="span">
  ![](../../assets/content/resources/images/js-adhoc-ca-beer-wine-view-simple_420x198.png)
  <figcaption markdown="span">*Figure 49:* <a id="FMSalesDatainAHView"></a>FoodMart Sales data in an Ad Hoc View</figcaption>
</figure>

In the course of this example, we have unearthed questions we had not thought to ask previously: is the lack of beer sales part of a trend in this store’s overall beverage sales? We can answer other questions, such as whether the store’s overall sales lag across all products, or whether another product’s sales make up for the lack of beer sales.

Alternately, we could look at the best performing stores in each category or product to try to understand the secrets to their success. Ranking and sorting can be very helpful in this type of analysis when comparing many values. Your MDX statements can include any imaginable statistical functions. For example, you could include arbitrarily complex expressions to show the top or bottom percent of any measure.

|   |
| --- |
| `select [Product].[All Products].[Drink].[Alcoholic Beverages].[Beer and Wine].Children ON COLUMNS`<br>`Crossjoin([Store].[All Stores].[USA].[CA].Children, {[Measures].[Store Sales]}) ON ROWS`<br>`from [Sales]`<br>`where [Time].[2012].[Q4].[12]` |

We can show analysis data as a graphical chart, just as might be defined in a report. This chart shows the same data as the sample above, but in a vertical 3D bar chart:

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-chart.png)
  <figcaption markdown="span">*Figure 50:* Chart of Beer and Wine Sales in California</figcaption>
</figure>

The chart focuses on aggregated data, that is, the totals for all the sales at any dimensional coordinates. This is not to imply that analysis supplants transactional reporting. Analysis provides transactional reporting on demand by showing your data in different contexts and at different levels of roll up.

Examining the basic row data is still very helpful in furthering your understanding of a particular area. For example, in the table, use ![](../../assets/content/resources/images/ja-pro-zoom-on-drill.png) to drill-through to the wine sales for San Francisco to show detailed transactional information. You are looking at individual rows of data to understand this one store’s wine sales in December of 2012 (table is truncated).

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-admin-drillthrough_598x158.png)
  <figcaption markdown="span">*Figure 51:* Drill-through Table of San Francisco Beer And Wine Sales</figcaption>
</figure>
