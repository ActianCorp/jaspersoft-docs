---
title: "Ad Hoc View Types"
---

# <a id="ad_hoc_reports_2012736005_1222712"></a>Ad Hoc View Types

The Ad Hoc Editor allows you to select from three view types:

- [Tables](#ad_hoc_reports_2012736005_1215837), which are used to view values in the database and to summarize the values in columns.
- [Charts](#ad_hoc_reports_2012736005_1232316), which compare one or more measures across multiple sets of related fields.
- [Crosstabs](#ad_hoc_reports_2012736005_1216150), which aggregate data across multiple dimensions.

This section provides an overview of each view type. The design and content tasks for working with each type of view are discussed in more detail in the following sections:

- For more information on table views, see [Working with Tables](adhoc-tables.md#ad_hoc_reports_2012736005_1227087).
- For more information on chart views, see [Working with Charts](adhoc-charts.md).
- For more information on crosstab views, see [Working with Standard Crosstabs](adhoc-crosstabs-standard.md#ad_hoc_reports_2012736005_1239193).

## <a id="ad_hoc_reports_2012736005_1215837"></a>Tables

The architecture of a table view consists of columns, rows, and groups.

Columns in a table correspond to the columns in the data source. They are included by adding fields or measures to the table in the Ad Hoc view.

Rows correspond to rows in the database. The information in each row depends on what columns are included in the table.

Using groups, rows can be grouped by identical values in any field with intermediate summaries for each grouped value. For example, a table view of product orders might contain columns to show the dates and amounts of each order, and its rows might be grouped by city and product.

<table markdown="1">
<tr>
<td markdown="span"> </td>
<td markdown="span">Date Placed</td>
<td markdown="span">Date Filled</td>
<td markdown="span">Payment Received</td>
</tr>
<tr>
<td colspan="4" markdown="span">**City A**</td>
</tr>
<tr>
<td colspan="4" markdown="span">**Product 01**</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span">**Product 01 totals:**</td>
<td markdown="span"> </td>
<td markdown="span">**Count**</td>
<td markdown="span">**Sum**</td>
</tr>
<tr>
<td colspan="4" markdown="span">**Product 02**</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span">**Product 02 totals:**</td>
<td markdown="span"> </td>
<td markdown="span">**Count**</td>
<td markdown="span">**Sum**</td>
</tr>
<tr>
<td colspan="4" markdown="span">**Product 03**</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span">**Product 03 totals:**</td>
<td markdown="span"> </td>
<td markdown="span">**Count**</td>
<td markdown="span">**Sum**</td>
</tr>
<tr>
<td markdown="span">**City A totals:**</td>
<td markdown="span"> </td>
<td markdown="span">**Count**</td>
<td markdown="span">**Sum**</td>
</tr>
<tr>
<td colspan="4" markdown="span">**City B**</td>
</tr>
<tr>
<td colspan="4" markdown="span">**Product 01**</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">Date</td>
<td markdown="span">Date</td>
<td markdown="span">Amount</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">...</td>
<td markdown="span">...</td>
<td markdown="span">...</td>
</tr>
</table>

For more information on working with tables, see [Working with Tables](adhoc-tables.md#ad_hoc_reports_2012736005_1227087).

## <a id="ad_hoc_reports_2012736005_1232316"></a>Charts

Charts summarize the data graphically. Types of charts include bar chart, line chart, and pie chart, among others. With the exception of time series and scatter charts, each type of chart compares summarized values for a group. For example, the **Chart** tab might show the data in a bar chart that compared the sum of Payments Received for each of the products in each of the cities.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Total Payments Received</td>
</tr>
<tr>
<td colspan="3" markdown="span">![](../../assets/content/resources/images/js-AdHoc-ChartExample_430x282.png)</td>
</tr>
<tr>
<td markdown="span">**City A**</td>
<td markdown="span">**City B**</td>
<td markdown="span">**City C**</td>
</tr>
<tr>
<td colspan="3" markdown="span">![](../../assets/content/resources/images/js-AdHoc-ChartExample-legend.png)</td>
</tr>
</table>

Time series and scatter charts use time intervals to group data.

For more information on working with charts, see [Working with Charts](adhoc-charts.md).

## <a id="ad_hoc_reports_2012736005_1216150"></a>Crosstabs

Crosstabs are more compact representations than tables. They show only aggregate values, rather than individual database values. Columns and rows specify the dimensions for grouping. Cells contain the summarized measurements. For instance, the example above could be displayed in a crosstab with columns grouped by sales manager and year.

<table markdown="1">
<tr>
<td rowspan="2" colspan="2" markdown="span"> </td>
<td colspan="3" markdown="span">**Tom**</td>
<td colspan="3" markdown="span">**Harriet**</td>
<td rowspan="2" markdown="span">**Manager Totals**</td>
</tr>
<tr>
<td markdown="span">**2012**</td>
<td markdown="span">**2013**</td>
<td markdown="span">**Year Totals**</td>
<td markdown="span">**2012**</td>
<td markdown="span">**2013**</td>
<td markdown="span">**Year Totals**</td>
</tr>
<tr>
<td rowspan="4" markdown="span">**City A**</td>
<td markdown="span">**Product 01**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
<tr>
<td markdown="span">**Product 02**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
<tr>
<td markdown="span">**Product 03**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
<tr>
<td markdown="span">**Product Totals**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
<tr>
<td rowspan="2" markdown="span">**City B**</td>
<td markdown="span">**Product 01**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">Payment Received</td>
<td markdown="span">Payment Received</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
<tr>
<td markdown="span">**...**</td>
<td markdown="span">...</td>
<td markdown="span">...</td>
<td markdown="span">**...**</td>
<td markdown="span">...</td>
<td markdown="span">...</td>
<td markdown="span">**...**</td>
<td markdown="span">**...**</td>
</tr>
<tr>
<td colspan="2" markdown="span">**City Totals**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
<td markdown="span">**Payment Received**</td>
</tr>
</table>

For more information on working with crosstabs, see [Working with Standard Crosstabs](adhoc-crosstabs-standard.md#ad_hoc_reports_2012736005_1239193).

OLAP connection-based crosstabs behave differently than those created from Topics or Domains. See [Working with Topics](adhoc-topics.md#ad_hoc_reports_2012736005_1217903).
