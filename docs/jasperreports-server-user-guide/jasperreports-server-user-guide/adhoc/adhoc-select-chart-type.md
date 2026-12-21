---
title: "The Visualization Selector"
---

# <a id="ad_hoc_reports_2012736005_1239355"></a>The Visualization Selector

The Visualization Selector lets you switch between Ad Hoc view types, allowing you to choose the best way to represent your information in the Ad Hoc view, including:

- Table, which displays values corresponding to the rows and columns in the data source.

- Crosstab, which compares one or more values across multiple sets of related fields.

- Column, which compares values displayed as columns.

- Bar, which compares values displayed as bars.

- Line, which compares values displayed as points connected by lines.

- Area, which compares values displayed as shaded areas.

- Spider, which compares three or more values on a series of spokes. Spider charts can use columns, lines, or areas to display values.

- Dual- and Multi-Axis, which display values using two or more measures.

- Time Series, which compares time intervals displayed as points connected by lines. The Time Series chart type is only available for non-OLAP charts.

- Scatter, which compares values as individual points arrayed across both axes of a chart.

- Bubble, which compares three measures displayed as circles of varying sizes arrayed across both axes of a chart.

- Pie, which compares values displayed as slices of a circular graph.

- Range, which displays values such as heat and tree maps. Only the Heat Map chart is available for OLAP data sources.

- Gauge, which displays values as a radial or arc gauge, based on a defined minimum and maximum measure setting.

!!! note "Note"

    JasperReports Server has limited support for scatter charts created in some older versions. You can use the Ad Hoc views for those scatter charts to generate new reports, but you cannot edit them

**To select a new visualization type**

1. In the Ad Hoc Editor tool bar, click the ![](../../assets/content/resources/images/js-icon-column-simple_20x20.png) icon to display the **Select Visualization Type** window.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-AdHoc-Charts-SelectChartType.png)
  <figcaption markdown="span">*Figure 82:* Select Visualization Type Window, for Old Layout Band</figcaption>
</figure>

<figure markdown="span">
  ![](../../assets/content/resources/images/js-AdHoc-Charts-SelectChartType-newLB-.png)
  <figcaption markdown="span">*Figure 83:* Select Visualization Type Window, for New Layout Band</figcaption>
</figure>

1. Click the type of visualization that you want to apply to your report. The selected visualization type is outlined in blue. The Visualization Selector displays a description of the selected visualization and the number of fields and measures that it uses.
2. Click **Apply and Close** to use the visualization type.

The following table describes the available visualization types, and the rules (if any) affecting their use:

**HTML5 Visualization Types**

| Icon | Description |
| --- | --- |
| **Data Grid** | **Data grids display values from the data source in columns and rows as either individual or aggregate values.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-grid-crosstab.png) | **Crosstab** - Compares one or more measures across multiple sets of related fields.<br>For both Old and New Layout Band:<br>• Add fields and measures to Columns and Rows.<br>• The crosstab will appear after the first measure is added. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-grid-table.png) | **Table** - Displays values corresponding to the columns and rows in the data source.<br>For both Old and New Layout Band:<br>• Add fields and measures to Columns.<br>• Place fields in Groups to categorize rows by one or more shared column values." |
| **Column and Bar** | **Column charts compare values displayed as columns and bars.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-column.png) | **Column** - Multiple measures of a group are depicted as individual columns.<br>For Old Layout Band:<br>• Add zero or more fields to the Rows.<br>• Add one or more fields and measures to Columns.<br>For New Layout Band:<br>• Add fields to Y-axis and or Columns.<br>• Add measures to Y-axis.<br>The drop areas are same for **Stacked Column**, and **Percent Column**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-columnStacked.png) | **Stacked Column** - Multiple measures of a group are depicted as portions of a single column whose size reflects the aggregate value of the group. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-columnPercent.png) | **Percent Column** - Multiple measures of a group are depicted as portions of a single column of fixed size. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-spiderColumn.png) | **Spider Column** - Multiple measures of a group are depicted as portions of individual "columns" along a spoked chart.<br>For Old Layout Band:<br>• Add zero or more fields to Rows.<br>• Add one or more measures to Columns.<br>For New Layout Band:<br>• Add fields to Radial axis and/or Columns.<br>• Add measures to Columns. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-bar.png) | **Bar** - Multiple measures of a group are depicted as individual bars.<br>For Old Layout Band:<br>• Add one or more fields and or measures to Columns.<br>• Add zero or more fields to Rows.<br>For New Layout Band:<br>• Add fields to X-axis and/or Bars.<br>• Add measures to X-axis.<br>The drop areas are same for **Stacked Bar**, and **Percent Bar**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-barStacked.png) | **Stacked Bar** - Multiple measures of a group are depicted as portions of a single bar whose size reflects the aggregate value of the group. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-barPercent.png) | **Percent Bar** - Multiple measures of a group are depicted as portions of a single bar of fixed size. |
| **Line and Area** | **Line charts compare values displayed as points connected by lines.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-line.png) | **Line** - Displays data points connected with straight lines.<br>For Old Layout Band:<br>• Add one time or date field in Rows.<br>• Add zero or more fields in Columns.<br>• Add one or more measures to Columns.<br>For New Layout Band:<br>• Add one time or stage-based field to X-axis.<br>• Add fields or measures to Lines. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-spline.png) | **Spline** - Displays data points connected with a fitted curve.<br>For Old and New Layout Band the drop areas are same as the Line chart. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-spiderLine.png) | **Spider Line** - Displays data points connected with straight lines on a spoked chart.<br>For Old Layout Band:<br>• Add zero or more fields in Rows.<br>• Add one or more measures in Columns.<br>For New Layout Band:<br>• Add fields to Radial axis and/or Lines.<br>• Add measures to Lines. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-area.png) | **Area** - Displays data points connected with a straight line and a color below the line. Groups are displayed as transparent overlays.<br>For Old Layout Band:<br>• Add one Time or Date fields in Rows.<br>• Add zero or more fields in Columns.<br>• Add one or more measures in Columns.<br>For New Layout Band:<br>• Add time or stage-based fields to X-axis.<br>• Add fields or measures to Areas.<br>The drop areas are same for **Stacked Area**, **Percent Area**, and **Area spline**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-areaStacked.png) | **Stacked Area** - Displays data points connected with a straight line and a solid color below the line. Groups are displayed as solid areas arranged vertically, one on top of another. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-areaPercent.png) | **Percent Area** - Displays data points connected with a straight line and a solid color below the line. Groups are displayed as portions of an area of fixed size, and arranged vertically one on top of another. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-areaSpline.png) | **Area Spline** - Displays data points connected with a fitted curve and a color below the line. Groups are displayed as transparent overlays. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-spiderArea.png) | **Spider Area** - Displays data points connected with straight lines and a solid color between the line and the center of a spoked chart. Groups are displayed as transparent overlays.<br>For Old Layout Band:<br>• Add zero or more fields in Rows.<br>• Add one or more measures in Columns.<br>For New Layout Band:<br>• Add fields to Radial axis and/or Areas.<br>• Add measures to Areas. |
| **Dual and Multi-Axis** | **Dual and multi-axis charts compare two or more measures, using multiple charting types or multiple axes.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-ColumnLine.png) | **Column Line** - Displays leftmost measures as columns, last measure as a line.<br>For Old Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns and Lines drop area.<br>- Fields and dimensions can be placed only in the X-axis drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-stackedColumnLine.png) | **Stacked Column Line** - Displays leftmost measures as stacked bars, last measure as a line.<br>For Old Layout Band:<br>- Requires three or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band the drop areas are same as **Column Line chart**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-columnSpline.png) | **Column Spline** - Displays leftmost measures as columns, last measure as a spline.<br>For Old Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band the drop areas are same as **Column Line chart**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-stackedColumnSpline.png) | **Stacked Column Spline** - Displays leftmost measures as stacked columns, last measure as a line.<br>- Requires three or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band the drop areas are same as **Column Line chart**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-multiAxisLine.png) | **Multi-Axis Line** - Displays each measure as a separate axis line.<br>For Old Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout band:<br>- Requires two or more measures.<br>- Measures must be placed in the Lines drop area.<br>- Fields and dimensions can be placed only in the X-axis drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-multiAxisSpline.png) | **Multi-Axis Spline** - Displays each measure as a separate axis spline.<br>For Old Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band the drop areas are same as **Multi-Axis Line** chart. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-multiAxisColumn.png) | **Multi-Axis Column** - Displays each measure as a separate axis column.<br>For Old Layout Band:<br>- Requires two or more measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields and dimensions can be placed only in the Rows drop area.<br>For New Layout Band:<br>- Requires two or more Measures.<br>- Measures must be placed in the Columns drop area.<br>- Fields can be placed only in the X-axis drop area. |
| **Time Series** | **Time Series charts illustrate data points at successive time intervals.**<br>!!! note "Note" Set the grouping option for the time or date field to “Day” or smaller interval. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-line.png) | **Line** - Displays date and time data points connected with straight lines.<br>For Old Layout Band:<br>- Requires a single Date/Time field in the Rows drop area.<br>For New Layout Band:<br>- The fields Date/Time must be placed in Time axis drop area.<br>- Fields or measures must be placed in the Lines drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-spline.png) | **Spline** - Displays date and time data points connected with a fitted curve.<br>For Old Layout Band:<br>- Requires a single date/time field in the Rows drop area.<br>For New Layout Band the drop areas are same as **Time Series Line**. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-area.png) | **Area** - Displays date and time data points connected with a straight line and a color below the line. Groups are displayed as transparent overlays.<br>For Old Layout Band:<br>- Requires a single date/time field in the Rows drop area.<br>For New Layout Band:<br>- Time or Date field must be placed in Time axis.<br>- Fields and Measures can be placed in the Areas drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-areaSpline.png) | **Area Spline** - Displays date and time data points connected with a fitted curve and a color below the line. Groups are displayed as transparent overlays.<br>For Old Layout Band:<br>- Requires a single date/time field in the Rows drop area.<br>- The field must be set to the "day" group function.<br>For new Layout Band:<br>- Time or Date field must be placed in Time axis.<br>- Fields and Measures can be placed in the Areas drop area. |
| **Scatter** | **Shows the correlation between two or three measures.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-scatter.png) | **Scatter** - Displays first measure as the x-axis, the second measure as the y-axis. Other fields and dimensions in the column group become data points.<br>For old Layout Band:<br>- Requires exactly two measures.<br>- Measures must be placed in the Columns drop area.<br>For New Layout Band:<br>- Measures must be placed in the X-axis and Y-axis drop area.<br>- Fields must be placed in the Values and Color By drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-bubble.png) | **Bubble** - Displays the first measure as the x-axis, the second measure as the y-axis, and the third measure determines the size of the disk.<br>For Old Layout Band:<br>- Requires exactly three measures in the Columns drop area.<br>- The measures cannot be placed between other fields.<br>For New Layout Band:<br>- Three Measures must be placed in the X-axis, Y-axis and Size drop area.<br>- Fields can be placed in the Values and Color By drop area. |
| **Pie** | **Pie charts display values as slices of a circular graph.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-pie.png) | **Pie** - Multiple measures of a group are displayed as sectors of a circle.<br>For Old Layout Band:<br>• Add one or more fields<br>• Add one or more measures to Columns and, or Rows<br>For New Layout Band:<br>• Add fields to Slices and Multiples.<br>• Add measures to Multiples. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-dualPie.png) | **Dual Pie** - Multiple measures of a group are displayed as sectors of concentric circles.<br>For Old Layout Band:<br>- Requires at least one measure and one field.<br>- Fields must be placed in the Rows drop area. Only one field can be placed in the Rows drop areaif it contains a measure.<br>- Two fields can be placed in the Rows location if it contains no measures.<br>- Multiple measures are allowed in the Rows drop area, but only one measure is allowed in the Columns drop area.<br>For New Layout Band:<br>- Requires two fields to the Levels drop area<br>- One Measure can be placed in the Value drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-semiPie.png) | **Semi-Pie** - Multiple measures of a group are displayed as sectors of a half-circle.<br>For Old Layout Band:<br>• Add one or more fields<br>• Add one or more measures to Columns and, or Rows<br>For New Layout Band:<br>• Add fields to Slices and Multiples.<br>• Add measures to Multiples |
| **Range** | **Range charts display values as heat maps.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-HeatMap.png) | **Heat Map** - Individual values are represented as colors.<br>For old Layout Band:<br>Non-OLAP:<br>- One field, followed by one Measure, required in the Columns drop area.<br>- One field is required in the row drop area.<br>OLAP:<br>- One Dimension level, followed by one Measure, required in the Columns location.<br>- One Dimension level is required in the Rows drop area.<br>For New Layout Band:<br>- Requires one Field to X-axis and one to Y-axis drop area.<br>- One Measure can be placed to Value drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-TimeSeriesHeatMap.png) | **Time Series Heat Map** - Individual values across dates/times represented as colors.<br>For Old Layout Band:<br>- One Measure required in the Columns drop area.<br>- One Date/Time field is required in the Rows drop area.<br>- Only available for non-OLAP data sources.<br>For New Layout Band:<br>- Requires one Date/Time Field to the Time Axis drop area.<br>- One Measure can be placed in the Value drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-dualMeasureTreeMap.png) | **Dual Measure Tree Map** - Displays data as color-coded rectangles. The size of each rectangle is proportional to the first measure and the color represents the second measure.<br>- Two Measures are required in the Columns drop area.<br>- One field is required in the Rows drop area.<br>- Only available for non-OLAP data sources.<br>For New Layout Band:<br>- Requires one Measure each to the Size and Color drop area.<br>- One Field is required in the Category drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-treeMap.png) | **Tree Map** - Displays data as rectangles. The size of each rectangle is proportional to the measure of the data that it represents. The tree map displays nested rectangles when you have more than one field. The parent rectangle represents the leftmost measure while the nested rectangles represent the current level of aggregation. Click a parent rectangle to drill down to the nest rectangles.<br>For Old Layout Band:<br>- One Measure required in the Columns drop area.<br>- One or more fields required in the Rows drop area.<br>- Only available for non-OLAP data sources.<br>For New Layout Band:<br>- One Measure is required in the Size drop area.<br>- One or more Fields required in the Category drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-parentTreeMap.png) | **Parent Tree Map** - Displays data as nested rectangles. The size of each rectangle is proportional to the measure of the data that it represents. The nested rectangles represent the current level of aggregation while the larger rectangle represents the parent level in the hierarchy. Click a parent rectangle to drill down to the nest rectangles.<br>For Old Layout Band:<br>- One Measure required in the Columns drop area.<br>- Two or more Fields required in the Rows drop area.<br>- Only available for non-OLAP data sources.<br>For New Layout Band:<br>- One Measure is required in the Size drop area.<br>- Two or more Fields required in the Category drop area. |
| **Gauges** | **Gauges display values as a portion of a radial or arc gauge.** |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-gaugePercent.png) | **Gauge** - Displays a single data value as a portion of a circle. The length of the circle is the data's numeric value proportional to the maximum size defined for the measure.<br>For Old Layout Band:<br>- One or more Measures required in the Columns drop area.<br>- One or more Fields required in the Columns drop area.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.<br>For New Layout Band:<br>- One or more Measure is required in the Values drop area.<br>- One or more Fields required in the Multiples drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-gaugeMulti.png) | **Multi-level Gauge** - Displays one or more data values as concentric circles. Each circle represents a measure and the length of the circle is the data's numeric value proportional to the maximum size defined for the measures.<br>- Two or more Measures required in the Columns drop area.<br>- One or more Fields required in the Columns drop area.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.<br>For New Layout Band:<br>- Two or more Measure are required in the Values drop area.<br>- One or more Fields required in the Multiples drop area. |
| ![](../../assets/content/resources/images/js-AdHoc-icon-chart-gaugeArc.png) | **Arc Gauge** - Displays a single data value as a portion of a semi-circular arc. The length of the arc is the data's value proportional to the maximum size defined for the measure.<br>For Old Layout Band:<br>- One or more Measures required in the Columns drop area.<br>- One or more Fields required in the Rows drop area.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.<br>For New Layout Band:<br>- One or more Measure is required in the Values drop area.<br>- One or more Fields is required in the Multiples drop area. |
