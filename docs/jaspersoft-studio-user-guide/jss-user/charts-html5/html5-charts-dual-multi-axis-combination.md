---
title: "Example of a Column-Spline Chart"
---

# <a id="jss-user_commercial_charts_2627583657_1027869"></a>Example of a Column-Spline Chart

This example shows how to create a column-spline chart that plots average freight and total orders per country. It then shows how to switch to advanced configuration, edit your chart, and add a series.

A similar dialog is used for the following types of charts:

- Dual- and multi-axis charts that use different scales for each y-axis. (This enables you to compare data items easily with very different scales.)
- Combination charts that display multiple data series in a single chart that combines the features of two different charts.

!!! note "Note"

    The following chart types use this dialog: ColumnLine, ColumnSpline, StackedColumnLine, StackedColumnSpline, MultiAxisLine, MultiAxisSpline, MultiAxisColumn.

## Creating the Chart Using Simple Configuration

**To create the report for the chart**

1. Create a new, blank report using the Sample DB data adapter and the following query:

`select * from orders where shipcountry = 'GERMANY'`

Click **Next**.

2. Click ![](../../assets/content/resources/images/jss-icon-select-all-fields.png) to select all the fields. Click **Finish**.
3. Delete all bands except for **Title** and **Summary**.
4. Enlarge the **Summary** band to 500 pixels by changing the **Height** entry in the **Band Properties** view.

**To create the chart using a simple configuration**

1. Click ![](../../assets/content/resources/images/jss-icon-html5-chart.png)**HTML5 Charts** in the **Components Pro** section of the **Palette**. The cursor changes ![](../../assets/content/resources/images/jss-icon-loaded-palette-element.png) to show that an element is selected. Click and drag in the Summary band to size and place the chart.
2. In the **HTML5 Chart Edit Dialog**, select **ColumnSpline**. If you are prompted to confirm, click **Yes**.
3. Click the **Data Configuratio**n tab.

The **HTML5 Chart Edit Dialog** is displayed.

<figure markdown="span">
  ![](../../assets/content/resources/images/Simple-Configuration-for-Column-Spline-Chart.png)
  <figcaption markdown="span">*Figure 254:* Simple Configuration for Column-Spline Chart</figcaption>
</figure>

4. Enter the following to create your category:
    - **Category Expression**:`$F{SHIPCOUNTRY}`
    - **Ordering**: **Ascending**
5. Select Series 1 and configure the first measure for total freight. This measure is used for columns. You can change this using advanced configuration:
    - **Value Expression**: `$F{FREIGHT}`
    - **Aggregation Function**: `Average`
    - **Tooltip Expression**: `"Average Freight"`
6. Select Series 2 from the drop-down and configure the second measure for total orders. This measure is used for spline:
    - **Value Expression**: `$F{ORDERID}`
    - **Aggregation Function**: `DistinctCount`
    - **Tooltip Expression**: `"Total Orders"`
7. Click **OK** to return to design view.
8. Save and preview your report. It should look like the following figure.

<figure markdown="span">
  ![](../../assets/content/resources/images/html5-charts-columnspline-simple-result.png)
  <figcaption markdown="span">*Figure 255:* Column Spline Chart</figcaption>
</figure>

## Using Advanced Configuration

You can use advanced configuration to modify your measures and to add a series level.

**To use advanced configuration to edit measures**

A simple configuration lets you add a measure, but does not let you choose set whether the measure is used for columns or spline. To change this setting, use advanced configuration to set the series property type (`column`, `line`, or `spline`).

1. From the design view, double-click the chart to open the **HTML5 Chart Edit Dialog**.
2. Click **Switch to advanced configuration**.

<figure markdown="span">
  ![](../../assets/content/resources/images/html5-charts-columnspline-advanced-coonfig.png)
  <figcaption markdown="span">*Figure 256:* Advanced Configuration for a Chart</figcaption>
</figure>

3. Select Measure1 and click **Modify**.

The **Measure** dialog is displayed. The dialog contains the settings generated when you created the measure in a simple configuration, although some of the settings have different names. If you want, you can use this dialog to change the name to Average Freight.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-html5-charts-columnspline-avgfreight.png)
  <figcaption markdown="span">*Figure 257:* Editing a Measure</figcaption>
</figure>

4. Click the **Advanced Properties** tab.

<figure markdown="span">
  ![](../../assets/content/resources/images/html5-charts--columnspline-measure.png)
  <figcaption markdown="span">*Figure 258:* Advanced Properties for a Measure in a Column-Spline Chart</figcaption>
</figure>

5. Click **Add** to specify the series type:
    - **Contributor**: `SeriesProperty`
    - **Property Name**: `type`
    - **Use Constant Value**: `spline`

Click **OK**, then click **OK** again.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-html5-charts-columnspline-editproperty.png)
  <figcaption markdown="span">*Figure 259:* Adding a Series Property</figcaption>
</figure>

!!! note "Note"

    The supported constant values for series property type are `column`, `line`, and `spline`.

6. Select Measure2 and click **Modify**.

The Measure dialog is displayed. If you want, you can change the name to Total Orders.

7. Click the **Advanced Properties** tab.
8. Click **Add** to specify the series type:
    - **Contributor**: `SeriesProperty`
    - **Property Name**: `type`
    - **Use Constant Value**: `column`

Click **OK**, then click **OK** again.

9. Click **OK** thrice to return to the design view, then save and preview the chart. The display has changed to reflect your settings.

<figure markdown="span">
  ![](../../assets/content/resources/images/html5-charts-columnspline-seriestype-result.png)
  <figcaption markdown="span">*Figure 260:* Chart After Changing the Measure Types</figcaption>
</figure>

**To add a series level**

1. From the design view, double-click the chart to open the **HTML5 Chart Edit Dialog**.
2. Make sure you are in the advanced configuration view of the **Data Configuration** tab.
3. Set the series type for any existing measures, as described above.
4. Click **Add** in the **Series Level** section to open the **Series Level** dialog.

<figure markdown="span">
  ![](../../assets/content/resources/images/html5-charts-columnspline-seirieslevel.png)
  <figcaption markdown="span">*Figure 261:* Adding a Series Level to a Column-Spline Chart</figcaption>
</figure>

5. Create a series with the following:
    - **Name**: `Year`
    - **Expression**: `new java.text.SimpleDateFormat ("yyyy").format($F{ORDERDATE})`
    - **Value Class Name**: `java.lang.Comparable`
    - **Order**: `Ascending`

Click **OK** twice to return to design view.

6. Save and preview the report.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-html5-charts-columnspline-series-result.png)
  <figcaption markdown="span">*Figure 262:* Adding a Series Level to a Column-Spline Chart</figcaption>
</figure>
