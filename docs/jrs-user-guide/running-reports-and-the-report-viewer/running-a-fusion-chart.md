# Running a Fusion Chart

The JasperReports Server commercial editions support Fusion charting, and include the Maps Pro, Charts Pro, and Widgets Pro component libraries.

Using the libraries, you can create visually appealing, animated, and interactive reports:

- Maps Pro - Color-coded maps covering all countries and regions of the globe.
- Charts Pro - Standard and stacked charts with animation and interactivity.
- Widgets Pro - Non-standard charts such as gauges, funnels, spark lines, and Gantt charts.

These components are based on Fusion libraries, which generate HTML5 output that is embedded in the HTML and PDF output. When a report containing a Maps, Charts, or Widgets Pro element is exported in a format other than HTML or PDF, the space used by the element remains blank.

Flash is no longer recommended.

For configuration information, see the *JasperReports Server Administrator Guide* for more information.

Fusion charts are created in Jaspersoft Studio Professional as JRXML reports and uploaded to the repository as a report unit.

**To find and run a chart example**

1. In the repository, locate the sample report **14. World Map**.
2. Click the report name to run the report.
3. In the **Input Controls** window, select **Food** as the product family that you want to view sales trends for and then click **OK**. The report appears, as shown in World Map Report with Flash Map.

    ![](../images/js-report-example-worldmap-69d858.png)

    *Figure 43: World Map Report with Flash Map*

4. To interact with the map, mouse-over any of the countries to see the full country name and, when it has data, the value for that country.
5. On the map, click **Canada** to launch the Interactive Sales Report, displaying the information for Canada only. From there, you can modify the underlying report as needed.

To upload JRXML reports, see [Adding Reports Directly to the Repository](../adding-reports-directly-to-the-repositor/index.md).
