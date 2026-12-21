---
title: "Overview of HTML5 Charts"
---

# <a id="jss-user_commercial_charts_2627583657_1024311"></a>Overview of HTML5 Charts

HTML5 charts are a flexible, interactive way to explore your data graphically. You can choose different levels of aggregation for rows and columns and create attractive interactive reports.

The following terminologies are used to describe HTML5 charts:

- **Values**: Static properties.

- **Expressions**: Dynamic properties.
- **Categories**: Rows. In a pie chart, the categories are the slices.
- **Levels**: Some chart types let you add multiple categories or series ranked hierarchically, with the topmost category set as Level 1. When you export a chart with multiple levels to JasperReports Server, users see a slider that they can use to select the level of aggregation. For example, you might have a chart that has three categories — Country, Region, and City — and users can choose a level for viewing the data.
- **Measures**: Measures contain summarized values. They are typically numeric fields that determine the length of bars, size of pie slices, location of points (in line charts), or the height of areas.
- **Series Contributors**: In the Design tab, these are defined at the measure level. In JRXML, these are defined as Series.

!!! note "Note"

    In HTML5 Charts, Jaspersoft Studio are similar to Ad Hoc charts in JasperReports Server.

Before you add a chart to your report, consider the best way to display your data. The following table describes the available chart types.

**<a id="jss-user_commercial_charts_2627583657_1024324"></a>HTML5 Chart Types**

<table markdown="1">
<tr>
<td markdown="span">Icon</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td colspan="2" markdown="span">Column charts - Compare values displayed as columns</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/column-icon.png)</td>
<td markdown="span">**Column**. Multiple measures of a group are depicted as individual columns.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-stacked-column.png)</td>
<td markdown="span">**Stacked Column**. Multiple measures of a group are depicted as portions of a single column whose size reflects the aggregate value of the group.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-charts-column-percent.png)</td>
<td markdown="span">**Percent Column**. Multiple measures of a group are depicted as portions of a single column of fixed size representing 100% of the amounts for a category. Used when you have three or more data series and want to compare distributions within categories and at the same time display the differences between categories.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Bar charts - Compare values displayed as bars</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-charts-bar.png)</td>
<td markdown="span">**Bar**. Graphically summarize and display categories of data to let users easily compare amounts or values among categories.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-icon-stacked-bar.png)</td>
<td markdown="span">**Stacked Bar**. Multiple measures of a group are depicted as portions of a single bar whose size reflects the aggregate value of the group.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-icon-stacked-percent-bar.png)</td>
<td markdown="span">**Percent Bar**. Multiple measures of a group are depicted as portions of a single bar of fixed size representing 100% of the amounts for a category. Used when you have three or more data series and want to compare distributions within categories and at the same time display the differences between categories.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Line charts - Compare values displayed as points connected by lines</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_22.jpg)</td>
<td markdown="span">**Line**. Displays data points connected with straight lines, typically to show trends.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_23.jpg)</td>
<td markdown="span">**Spline**. Displays data points connected with a fitted curve. Allow you to take a limited set of known data points and approximate intervening values.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_24.jpg)</td>
<td markdown="span">**Stacked Line**. Displays a series as a set of points connected by a line. Values are represented on the y-axis and categories are displayed on the x-axis. Lines do not overlap because they are cumulative at each point.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/stackedSpline-icon.png)</td>
<td markdown="span">**Stacked Spline**. Displays a series as a set of points connected with a fitted curve. Values are represented on the y-axis and categories are displayed on the x-axis. Lines do not overlap because they are cumulative at each point</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/percentLine-icon.png)</td>
<td markdown="span">**Stacked Percent Line**. A variation of a line chart in which each series adjoins but does not overlap the preceding series.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/percentSpline-icon.png)</td>
<td markdown="span">**Stacked Percent Spline**. A variation of a spline chart in which each series adjoins but does not overlap the preceding series.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Area charts - Compare values displayed as shaded areas. Compared to line charts, area charts emphasize quantities rather than trends.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_25.jpg)</td>
<td markdown="span">**Area**. Displays data points connected with a straight line and a color below the line. Groups are displayed as transparent overlays.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_26.jpg)</td>
<td markdown="span">**Stacked Area**. Displays data points connected with a straight line and a solid color below the line. Groups are displayed as solid areas arranged vertically, one on top of another.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_27.jpg)</td>
<td markdown="span">**Stacked Percent Area**. Displays data points connected with a straight line and a solid color below the line. Groups are displayed as portions of an area of fixed size, and arranged vertically one on top of each other.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-area-spline.png)</td>
<td markdown="span">**Area Spline**. Displays data points connected with a fitted curve and a color below the line. Groups are displayed as transparent overlays.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_29.jpg)</td>
<td markdown="span">**Stacked Area Spline**. Displays a series as a set of points connected by a smooth line with the area below the line filled in. Values are represented on the y-axis and categories are displayed on the x-axis. Areas do not overlap because they are cumulative at each point.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/percentAreaSpline-icon.png)</td>
<td markdown="span">**Stacked Percent Area Spline**. A variation of area spline charts that present values as trends for percentages, totaling 100% for each category.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Pie charts - Compare values displayed as slices of a circular graph</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/15_30.jpg)</td>
<td markdown="span">**Pie**. Multiple items of a single group are displayed as sectors of a circle.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-chart-dualLevelPie.png)</td>
<td markdown="span">**Dual-Level Pie**. A variation of pie charts that present the grouped values in two concentric circles. The inner circle represents the coarsest grouping level in the data. In Jaspersoft Studio, note these rules about data configuration for dual-level pie charts:<br>- Only one measure is displayed (the first)<br>- The last row level is rendered as the outer pie<br>- The next to the last row level is rendered as the inner pie. If only one row level is defined, the inner pie consists of a single section representing the total</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Only one measure is displayed (the first)</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">The last row level is rendered as the outer pie</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">The next to the last row level is rendered as the inner pie. If only one row level is defined, the inner pie consists of a single section representing the total</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-semi-pie.png)</td>
<td markdown="span">**Semi-Pie**. Multiple measures of a group are displayed as sectors of a half-circle.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Scatter and Bubble Charts - Show the extent of correlation, if any, between the values of observed quantities.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/scatter-icon.png)</td>
<td markdown="span">**Scatter**. Displays a single point for each point in a data series without connecting the points.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-chart-bubble.png)</td>
<td markdown="span">**Bubble**. Compares the relationships between the three measures displayed on the x-y axis. The location and size of each bubble indicates the relative values of each data point.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Multi-Axis Charts - Compare trends in two or more data sets whose numeric range differs greatly.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/multiAxisColumn-icon.png)</td>
<td markdown="span">**Multi-Axis Column**. A column chart with two series and two axis ranges.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/multiAxisLine-icon.png)</td>
<td markdown="span">**Multi-Axis Line**. A line chart with two series and two axis ranges.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/multiAxisSpline-icon.png)</td>
<td markdown="span">**Multi-Axis Spline**. A spline chart with two series and two axis ranges.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Combination Charts - Display multiple data series in a single chart, combining the features of an area, bar, column, or line charts.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/columnLine-icon.png)</td>
<td markdown="span">**Column Line**. Combines the features of a column chart with a line chart.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/columnSpline-icon.png)</td>
<td markdown="span">**Column Spline**. Combines the features of a column chart with a spline chart.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/stackedColumnLine-icon.png)</td>
<td markdown="span">**Stacked Column Line**. Combines the features of a stacked column chart with a line chart.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/stackedColumnSpline-icon.png)</td>
<td markdown="span">**Stacked Column Spline**. Combines the features of a stacked column chart with a line chart.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Time Series Charts - Illustrate data points at successive time intervals. Also called Fever Chart.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/timeSeriesArea-icon.png)</td>
<td markdown="span">**Time Series Area**. Displays data points over time connected with a straight line and a color below the line.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/timeSeriesAreaSpline-icon.png)</td>
<td markdown="span">**Time Series Area Spline**. Displays data points over time connected with a fitted curve and a color below the line.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/timeSeriesLine-icon.png)</td>
<td markdown="span">**Time Series Line**. Displays data points over time connected with straight lines.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/timeSeriesSpline-icon.png)</td>
<td markdown="span">**Time Series Spline**. Displays data points over time connected with a fitted curve.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Spider Charts - Display data in line or data bars arranged on a circular spider web chart. It is also called a Radar Chart.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-chart-spiderColumn.png)</td>
<td markdown="span">**Spider Column**. Plots one or more series over multiple common quantitative variables by providing axes for each variable arranged as spokes around a central point. The column variation of spider charts displays values as bars that extend out from the central point towards the edges of the circular web. The bar's length indicates the relative value.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-chart-spiderLine.png)</td>
<td markdown="span">**Spider Line**. Plots one or more series over multiple common quantitative variables by providing axes for each variable arranged as spokes around a central point. The line variation of spider charts displays values as points arranged around the circular web. The data points are joined by a line. Each point's distance from the central point indicates the relative value.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-html5-chart-spiderArea.png)</td>
<td markdown="span">**Spider Area**. Plots one or more series over multiple common quantitative variables by providing axes for each variable arranged as spokes around a central point. The area variation of spider charts is similar to the line variation, but the shape defined by the line that connects each series' points is filled with color.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Range Charts</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-heatmap.png)</td>
<td markdown="span">**Heat Map**. Represents data in a matrix format, using color coding to show values.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-heatmap-timeseries.png)</td>
<td markdown="span">**Time Series Heat Map**. Represents data across time in a heat map, using color coding to show values.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-dual-measure-tree.png)</td>
<td markdown="span">**Dual Measure Tree Map**. Displays data as color-coded rectangles. The size of each rectangle is proportional to the first measure and the color represents the second measure.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-tree.png)</td>
<td markdown="span">**Tree Map.** Displays data as rectangles. The size of each rectangle is proportional to the measure of the data it represents. The tree map displays nested rectangles when you have more than one field. The parent rectangle represents the leftmost measure while the nested rectangles represent the current level of aggregation. Click on a parent rectangle to drill down to the nest rectangles.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-icon-html5-one-parent-tree.png)</td>
<td markdown="span">**One Parent Tree Map**. Displays data as nested rectangles. The size of each rectangle is proportional to the measure of the data it represents. The nested rectangles represent the current level of aggregation while the larger rectangle represents the parent level in the hierarchy. Click a parent rectangle to drill down to the nest rectangles.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-tiles-icon.png)</td>
<td markdown="span">**Tile Map.** Displays data in the form of tiles aligned on a grid to create a pattern. The related data measure is displayed on each tile.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Gauge Charts</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-chart-gauge.png)</td>
<td markdown="span">**Gauge**. Displays a single data value as a portion of a circle. The length of the circle is the data's numeric value proportional to the maximum size defined for the measure.<br>- One or more Measures required in the Columns location.<br>- One or more Fields required in the Columns location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">One or more Measures required in the Columns location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">One or more Fields required in the Columns location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-chart-multilevel-gauge.png)</td>
<td markdown="span">**Multi-level Gauge**. Displays one or more data values as concentric circles. Each circle represents a measure and the length of the circle is the data's numeric value proportional to the maximum size defined for the measures.<br>- Two or more Measures required in the Columns location.<br>- One or more Fields required in the Columns location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Two or more Measures required in the Columns location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">One or more Fields required in the Columns location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
<tr>
<td markdown="span">![](../../assets/content/resources/images/jss-gaugeArc.png)</td>
<td markdown="span">**Arc Gauge**. Displays a single data value as a portion of a semi-circular arc. The length of the arc is the data's value proportional to the maximum size defined for the measure.<br>- One or more Measures required in the Columns location.<br>- One or more Fields required in the Rows location.<br>- Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">One or more Measures required in the Columns location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">One or more Fields required in the Rows location.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Define the minimum and maximum sizes, color stops, and layout on the Appearance tab.</td>
</tr>
</table>
