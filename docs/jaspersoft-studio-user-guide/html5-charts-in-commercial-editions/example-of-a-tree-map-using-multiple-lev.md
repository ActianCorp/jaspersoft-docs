# Example of a  Tree Map Using Multiple Levels and Advanced Formatting

A tree map shows hierarchical data as nested rectangles. The size of each rectangle is proportional to the measure of the data that it represents. Users can click a parent rectangle to drill through to the nest rectangles. Tree maps are a compact way of showing tree data and can help you see patterns in your data that are difficult to see in other ways.

This example shows a tree map for three levels of data: country, region, and city. The dialog shown in this example is used for TreeMap and OneParentTreeMap.

## Creating a Tree Map

**To create the report for the chart**

1. Create a new, blank report using the Sample DB data adapter and the query: `select * from orders order by shipcountry`.
2. Click **Next**.
3. Click ![](../images/jss-icon-select-all-fields-541b0a.png) to select all fields, then click **Finish**.
4. Delete all bands except for **Title** and **Summary**.
5. Enlarge the Summary band to 500 pixels by changing the **Height** entry in the **Band Properties** view.

**To create the chart**

1. Click ![](../images/jss-icon-html5-chart-9ea6d9.png) **HTML5 Charts** in the **Components Pro** section of the **Palette**. The cursor changes ![](../images/jss-icon-loaded-palette-element-3a3e03.png) to show that an element is selected. Click and drag in the Summary band to size and place the chart.

    The HTML5 Chart Edit Dialog is displayed.
2. Select your chart type. For this example, select **TreeMap**.
3. Click the Data Configuration tab.

    The HTML5 Chart Edit dialog is displayed.
4. Click ![](../images/jss-icon-ellipsis-6ee69b.png) next to Levels.

    The Categories dialog opens.

| ![](../images/jss-html5-charts-treemap-categories-9bf084.png) |
|---|
| *Figure 253: Defining Multiple Categories in a Chart* |

5. Select Category 1 and click Modify.

    The Expression Editor is displayed.
6. Enter your highest level of data for Category 1 then click **Finish**. For this example, enter:
    `$F{SHIPCOUNTRY}`.
7. Click **Add** in the Categories dialog, enter `$F{SHIPREGION}`, and click **Finish**.
8. Click **Add** in the Categories dialog, enter `$F{SHIPCITY}`, and click **Finish**.
9. When you have created all your levels, click **OK** to return to the HTML5 Chart Edit Dialog.
10. Enter the following to create the measure:
    - **Value Expression** – `$F{FREIGHT}.doubleValue()`
    - **Aggregation Function** – Sum
    - **Tooltip Expression** - "Total Freight"
11. Click OK, and save and preview the chart as HTML.

## Using Advanced Formatting Properties

When you preview the chart as HTML, you can click a rectangle to zoom in. However, you can see some problems with the chart view.

| ![](../images/jss-html5-charts-treemap-drilldown-issues-a428b0.png) |
|---|
| *Figure 254: Tree Map After Drill Through, Showing Formatting Issues* |

- When a country, such as the USA, is selected, the adjacent country is shown on the chart.
- The label to return to a higher level reads **undefined**.

You can use advanced formatting to set these properties. For more information about advanced formatting, see [Advanced Formatting of HTML5 Charts](advanced-formatting-of-html5-charts.md)

**To set advanced properties for the chart**

1. Return to Design view and double-click the chart to open the HTML5 Chart Edit dialog.
2. Click the Chart Formatting tab and click **Show Advanced Properties**.

| ![](../images/jss-html5-treemap-advanced-formatting-f1260a.png) |
|---|
| *Figure 255: Advanced Formatting Properties* |

3. Click **Add**.
4. The Chart Property dialog is displayed.

| ![](../images/jss-html5-charts-treemap-chart-property-d4db6b.png) |
|---|
| *Figure 256: Setting Advanced Chart Formatting* |

5. To prevent the names of other countries from showing on the border of the charts, enter the following, then click **OK**:
    - **Property name** – `plotOptions.treemap.dataLabels.overflow`
    - **Property value** – `none`
6. To change the text of the button, click **Add**, enter the following, then click **OK**:
    - **Property name** – `plotOptions.treemap.drillUpButton.text`
    - **Property value** – `Back`
7. Click **OK** to apply your properties and return to Design view.

Preview the chart in HTML to drill through and see your changes.

| ![](../images/jss-html5-charts-treemap-drilldown-fixed-38b271.png) |
|---|
| *Figure 257: Tree map after formatting issues have been corrected* |

| ![](../images/note-icon-ns-e85f88.png) | Static Highcharts properties are always recognized as <code>String</code>. If you have problems setting a static Boolean or numeric property, set it as an expression. For example, to set <code>plotOptions.series.dataLabels.enabled</code> to <code>false</code>, use the following JRXML:<br>&lt;hc:chartPropertyname="plotOptions.series.dataLabels.enabled"&gt; &lt;hc:propertyExpression&gt;&lt;!\[CDATA\[false\]\]&gt;&lt;/hc:propertyExpression&gt; &lt;/hc:chartProperty&gt; |
|---|---|
| <code>&lt;hc:chartPropertyname=&quot;plotOptions.series.dataLabels.enabled&quot;&gt; &lt;hc:propertyExpression&gt;&lt;!&#91;CDATA&#91;false&#93;&#93;&gt;&lt;/hc:propertyExpression&gt; &lt;/hc:chartProperty&gt;</code> |   |
