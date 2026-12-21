# The Visualization Selector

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

    !!! note
        JasperReports Server has limited support for scatter charts created in some older versions. You can use the Ad Hoc views for those scatter charts to generate new reports, but you cannot edit them

**To select a new visualization type**

1. In the Ad Hoc Editor tool bar, click the ![](../../images/js-icon-column-simple-20x20-3aad00.png) icon to display the **Select Visualization Type** window.

    ![](../../images/js-adhoc-charts-selectcharttype-35e4f0.png)

    *Figure 80: Select Visualization Type Window*

2. Click the type of visualization that you want to apply to your report. The selected visualization type is outlined in blue. The Visualization Selector displays a description of the selected visualization and the number of fields and measures that it uses.
3. Click **Apply and Close** to use the visualization type.

The following table describes the available visualization types, and the rules (if any) affecting their use:

**HTML5 Visualization Types**

| Icon | Description |   |
|---|---|---|
| **Data Grid** | **Data grids display values from the data source in columns and rows as either individual or aggregate values.** |   |
| ![](../../images/js-adhoc-icon-grid-crosstab-ab937b.png) | **Crosstab** - Compares one or more measures across multiple sets of related fields. |   |
| ![](../../images/js-adhoc-icon-grid-table-17a208.png) | **Table** - Displays values corresponding to the columns and rows in the data source. |   |
| **Column and Bar** | **Column charts compare values displayed as columns and bars.** |   |
| ![](../../images/js-adhoc-icon-chart-column-edb1f2.png) | **Column** - Multiple measures of a group are depicted as individual columns. |   |
| ![](../../images/js-adhoc-icon-chart-columnstacked-8dc24f.png) | **Stacked Column** - Multiple measures of a group are depicted as portions of a single column whose size reflects the aggregate value of the group. |   |
| ![](../../images/js-adhoc-icon-chart-columnpercent-739fe3.png) | **Percent Column** - Multiple measures of a group are depicted as portions of a single column of fixed size. |   |
| ![](../../images/js-adhoc-icon-chart-spidercolumn-df27b6.png) | **Spider Column** - Multiple measures of a group are depicted as portions of individual "columns" along a spoked chart. |   |
| ![](../../images/js-adhoc-icon-chart-bar-1f7ca9.png) | **Bar** - Multiple measures of a group are depicted as individual bars. |   |
| ![](../../images/js-adhoc-icon-chart-barstacked-1d4137.png) | **Stacked Bar** - Multiple measures of a group are depicted as portions of a single bar whose size reflects the aggregate value of the group. |   |
| ![](../../images/js-adhoc-icon-chart-barpercent-cf6b80.png) | **Percent Bar** - Multiple measures of a group are depicted as portions of a single bar of fixed size. |   |
| **Line and Area** | **Line charts compare values displayed as points connected by lines.** |   |
| ![](../../images/js-adhoc-icon-chart-line-31b946.png) | **Line** - Displays data points connected with straight lines. |   |
| ![](../../images/js-adhoc-icon-chart-spline-142632.png) | **Spline** - Displays data points connected with a fitted curve. |   |
| ![](../../images/js-adhoc-icon-chart-spiderline-b964e7.png) | **Spider Line** - Displays data points connected with straight lines on a spoked chart. |   |
| ![](../../images/js-adhoc-icon-chart-area-48e8d2.png) | **Area** - Displays data points connected with a straight line and a color below the line. Groups are displayed as transparent overlays. |   |
| ![](../../images/js-adhoc-icon-chart-areastacked-d7170e.png) | **Stacked Area** - Displays data points connected with a straight line and a solid color below the line. Groups are displayed as solid areas arranged vertically, one on top of another. |   |
| ![](../../images/js-adhoc-icon-chart-areapercent-f4bc28.png) | **Percent Area** - Displays data points connected with a straight line and a solid color below the line. Groups are displayed as portions of an area of fixed size, and arranged vertically one on top of another. |   |
| ![](../../images/js-adhoc-icon-chart-areaspline-0c16aa.png) | **Area Spline** - Displays data points connected with a fitted curve and a color below the line. Groups are displayed as transparent overlays. |   |
| ![](../../images/js-adhoc-icon-chart-spiderarea-a51a74.png) | **Spider Area** - Displays data points connected with straight lines and a solid color between the line and the center of a spoked chart. Groups are displayed as transparent overlays. |   |
| **Dual and Multi-Axis** | **Dual and multi-axis charts compare two or more measures, using multiple charting types or multiple axes.** |   |
| ![](../../images/js-adhoc-icon-chart-columnline-b28192.png) | **Column Line** - Displays leftmost measures as columns, last measure as a line.<br>- Requires two or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires two or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-stackedcolumnline-0efbf2.png) | **Stacked Column Line** - Displays leftmost measures as stacked bars, last measure as a line.<br>- Requires three or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires three or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-columnspline-ae2b1c.png) | **Column Spline** - Displays leftmost measures as columns, last measure as a spline.<br>- Requires two or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires two or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-stackedcolumnspline-b52a1e.png) | **Stacked Column Spline** - Displays leftmost measures as stacked columns, last measure as a line.<br>- Requires three or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires three or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-multiaxisline-32cd2c.png) | **Multi-Axis Line** - Displays each measure as a separate axis line.<br>- Requires two or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires two or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-multiaxisspline-ed06a4.png) | **Multi-Axis Spline** - Displays each measure as a separate axis spline.<br>- Requires two or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires two or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-multiaxiscolumn-a06ffc.png) | **Multi-Axis Column** - Displays each measure as a separate axis column.<br>- Requires two or more measures.<br>- Measures must be placed in the Columns location.<br>- Fields and dimensions can be placed only in the Rows location. |   |
|   | **•** | Requires two or more measures. |
|   | **•** | Measures must be placed in the Columns location. |
|   | **•** | Fields and dimensions can be placed only in the Rows location. |
| **Time Series** | **Time Series charts illustrate data points at successive time intervals.** |   |
| ![](../../images/js-adhoc-icon-chart-line-31b946.png) | **Line** - Displays date and time data points connected with straight lines.<br>- Requires a single date/time field in the Rows location.<br>- The field must be set to the "day" group function. |   |
|   | **•** | Requires a single date/time field in the Rows location. |
|   | **•** | The field must be set to the "day" group function. |
| ![](../../images/js-adhoc-icon-chart-spline-142632.png) | **Spline** - Displays date and time data points connected with a fitted curve.<br>- Requires a single date/time field in the Rows location.<br>- The field must be set to the "day" group function. |   |
|   | **•** | Requires a single date/time field in the Rows location. |
|   | **•** | The field must be set to the "day" group function. |
| ![](../../images/js-adhoc-icon-chart-area-48e8d2.png) | **Area** - Displays date and time data points connected with a straight line and a color below the line. Groups are displayed as transparent overlays.<br>- Requires a single date/time field in the Rows location.<br>- The field must be set to the "day" group function. |   |
|   | **•** | Requires a single date/time field in the Rows location. |
|   | **•** | The field must be set to the "day" group function. |
| ![](../../images/js-adhoc-icon-chart-areaspline-0c16aa.png) | **Area Spline** - Displays date and time data points connected with a fitted curve and a color below the line. Groups are displayed as transparent overlays.<br>- Requires a single date/time field in the Rows location.<br>- The field must be set to the "day" group function. |   |
|   | **•** | Requires a single date/time field in the Rows location. |
|   | **•** | The field must be set to the "day" group function. |
| **Scatter** | **Shows the correlation between two or three measures.** |   |
| ![](../../images/js-adhoc-icon-chart-scatter-6b365b.png) | **Scatter** - Displays first measure as the x-axis, the second measure as the y-axis. Other fields and dimensions in the column group become data points.<br>- Requires exactly two measures.<br>- Measures must be placed in the Columns location. |   |
|   | **•** | Requires exactly two measures. |
|   | **•** | Measures must be placed in the Columns location. |
| ![](../../images/js-adhoc-icon-chart-bubble-05dc75.png) | **Bubble** - Displays the first measure as the x-axis, the second measure as the y-axis, and the third measure determines the size of the disk.<br>- Requires exactly three measures in the Columns location.<br>- The measures cannot be placed between other fields. |   |
|   | **•** | Requires exactly three measures in the Columns location. |
|   | **•** | The measures cannot be placed between other fields. |
| **Pie** | **Pie charts display values as slices of a circular graph.** |   |
| ![](../../images/js-adhoc-icon-chart-pie-9e7af0.png) | **Pie** - Multiple measures of a group are displayed as sectors of a circle. |   |
| ![](../../images/js-adhoc-icon-chart-dualpie-da9006.png) | **Dual Pie** - Multiple measures of a group are displayed as sectors of concentric circles.<br>- Requires at least one measure and one field.<br>- Fields must be placed in the Rows location. Only one field can be placed in the Rows location if it contains a measure.<br>- Two fields can be placed in the Rows location if it contains no measures.<br>- Multiple measures are allowed in the Rows location, but only one measure is allowed in the Columns location. |   |
|   | **•** | Requires at least one measure and one field. |
|   | **•** | Fields must be placed in the Rows location. Only one field can be placed in the Rows location if it contains a measure. |
|   | **•** | Two fields can be placed in the Rows location if it contains no measures. |
|   | **•** | Multiple measures are allowed in the Rows location, but only one measure is allowed in the Columns location. |
| ![](../../images/js-adhoc-icon-chart-semipie-76a2e8.png) | **Semi-Pie** - Multiple measures of a group are displayed as sectors of a half-circle. |   |
| **Range** | **Range charts display values as heat maps.** |   |
| ![](../../images/js-adhoc-icon-chart-heatmap-9e9bcf.png) | **Heat Map** - Individual values are represented as colors.<br>Non-OLAP:<br>- One field, followed by one Measure, required in the Columns location.<br>- One field is required in the row location.<br>OLAP:<br>- One Dimension level, followed by one Measure, required in the Columns location.<br>- One Dimension level is required in the Rows location. |   |
|   | **•** | One field, followed by one Measure, required in the Columns location. |
|   | **•** | One field is required in the row location. |
|   | **•** | One Dimension level, followed by one Measure, required in the Columns location. |
|   | **•** | One Dimension level is required in the Rows location. |
| ![](../../images/js-adhoc-icon-chart-timeseriesheatmap-885d04.png) | **Time Series Heat Map** - Individual values across dates/times represented as colors.<br>- One Measure required in the Columns location.<br>- One Date/Time field is required in the Rows location.<br>- Only available for non-OLAP data sources. |   |
|   | **•** | One Measure required in the Columns location. |
|   | **•** | One Date/Time field is required in the Rows location. |
|   | **•** | Only available for non-OLAP data sources. |
| ![](../../images/js-adhoc-icon-chart-dualmeasuretreemap-429580.png) | **Dual Measure Tree Map** - Displays data as color-coded rectangles. The size of each rectangle is proportional to the first measure and the color represents the second measure.<br>- Two Measures are required in the Columns location.<br>- One field is required in the Rows location.<br>- Only available for non-OLAP data sources. |   |
|   | **•** | Two Measures are required in the Columns location. |
|   | **•** | One field is required in the Rows location. |
|   | **•** | Only available for non-OLAP data sources. |
| ![](../../images/js-adhoc-icon-chart-treemap-178b6e.png) | **Tree Map** - Displays data as rectangles. The size of each rectangle is proportional to the measure of the data that it represents. The tree map displays nested rectangles when you have more than one field. The parent rectangle represents the leftmost measure while the nested rectangles represent the current level of aggregation. Click a parent rectangle to drill down to the nest rectangles.<br>- One Measure required in the Columns location.<br>- One or more fields required in the Rows location.<br>- Only available for non-OLAP data sources. |   |
|   | **•** | One Measure required in the Columns location. |
|   | **•** | One or more fields required in the Rows location. |
|   | **•** | Only available for non-OLAP data sources. |
| ![](../../images/js-adhoc-icon-chart-parenttreemap-4890ae.png) | **Parent Tree Map** - Displays data as nested rectangles. The size of each rectangle is proportional to the measure of the data that it represents. The nested rectangles represent the current level of aggregation while the larger rectangle represents the parent level in the hierarchy. Click a parent rectangle to drill down to the nest rectangles.<br>- One Measure required in the Columns location.<br>- Two or more Fields required in the Rows location.<br>- Only available for non-OLAP data sources. |   |
|   | **•** | One Measure required in the Columns location. |
|   | **•** | Two or more Fields required in the Rows location. |
|   | **•** | Only available for non-OLAP data sources. |
| **Gauges** | **Gauges display values as a portion of a radial or arc gauge.** |   |
| ![](../../images/js-adhoc-icon-chart-gaugepercent-6d8b2e.png) | **Gauge** - Displays a single data value as a portion of a circle. The length of the circle is the data's numeric value proportional to the maximum size defined for the measure.<br>- One or more Measures required in the Columns location.<br>- One or more Fields required in the Columns location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |   |
|   | **•** | One or more Measures required in the Columns location. |
|   | **•** | One or more Fields required in the Columns location. |
|   | **•** | Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |
| ![](../../images/js-adhoc-icon-chart-gaugemulti-d14933.png) | **Multi-level Gauge** - Displays one or more data values as concentric circles. Each circle represents a measure and the length of the circle is the data's numeric value proportional to the maximum size defined for the measures.<br>- Two or more Measures required in the Columns location.<br>- One or more Fields required in the Columns location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |   |
|   | **•** | Two or more Measures required in the Columns location. |
|   | **•** | One or more Fields required in the Columns location. |
|   | **•** | Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |
| ![](../../images/js-adhoc-icon-chart-gaugearc-dfc977.png) | **Arc Gauge** - Displays a single data value as a portion of a semi-circular arc. The length of the arc is the data's value proportional to the maximum size defined for the measure.<br>- One or more Measures required in the Columns location.<br>- One or more Fields required in the Rows location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |   |
|   | **•** | One or more Measures required in the Columns location. |
|   | **•** | One or more Fields required in the Rows location. |
|   | **•** | Define the minimum and maximum sizes, color stops, and layout on the Appearance tab. |
