---
title: "Creating a Simple Chart"
---

# <a id="jss-user_charts_505037509_1028827"></a>Creating a Simple Chart

This section shows you how to use the Chart tool to build a report containing a Pie 3D chart and explore chart configuration.

**To add a chart to a report**

1. Create a report using the Sugar CRM data source.
2. Use this query to display the count of orders in different countries:

`select COUNT(*) as orders, shipcountry from orders group by shipcountry`

3. Drag the fields from the **Outline** to the **Detail** band to create a small table of values to display in the chart.

<figure markdown="span">
  ![](../../assets/content/resources/images/initial-report-design-3DPie.png)
  <figcaption markdown="span">*Figure 212:* Initial Report Design</figcaption>
</figure>

4. Expand the **Summary** band to 378 pixels.

<figure markdown="span">
  ![](../../assets/content/resources/images/summary-band-properties.png)
  <figcaption markdown="span">*Figure 213:* Summary Band Properties</figcaption>
</figure>

5. Drag the Chart tool from the Palette into the Summary band. The **Chart Wizard** opens.

<figure markdown="span">
  ![](../../assets/content/resources/images/chart-wizard.png)
  <figcaption markdown="span">*Figure 214:* Chart Wizard</figcaption>
</figure>

6. Select the **Pie 3D Chart**  and click **Next**.
7. Accept the default configuration and click **Finish**.
8. Expand the chart to fit the Summary band.

<figure markdown="span">
  ![](../../assets/content/resources/images/chart-summary-band.png)
  <figcaption markdown="span">*Figure 215:* Chart in Summary Band</figcaption>
</figure>

!!! note "Note"

    In the Design tab, the chart is a placeholder and does not display your data.

**To configure a chart**

1. Double-click the chart. The **Chart Data Configuration** window opens.

<figure markdown="span">
  ![](../../assets/content/resources/images/chart-data-config.png)
  <figcaption markdown="span">*Figure 216:* **Chart Wizard - Chart Data Configuration**</figcaption>
</figure>

2. Select the data to use in your chart.

!!! note "Note"

    The **Chart Data** tab shows the fields within the specified dataset. You find detailed descriptions of field types and their functionality in JasperReports Library Ultimate Guide.

3. Set `10` for **Max slices to show**. For a chart of many slices, this field specifies the number to show. A chart slice labeled Other contains the slices not shown.
4. On the **Dataset** tab, you can define the dataset within the context of the report.

You can use the **Reset on** controls to reset the dataset periodically. This is useful, for example, when summarizing data relative to a special grouping. Use the **Increment on** control to specify the events that trigger the addition of new values to the dataset. By default, each record of the chart's dataset corresponds to a value printed in the chart. You can change this behavior and force the engine to collect data at a specific time (for instance, every time the end of a group is reached).

Set **Reset on** to **Report** since you do not want the data to be reset, and leave **Increment Type** set to **None** so that each record is appended to your dataset.

<figure markdown="span">
  ![](../../assets/content/resources/images/chart-dataset-tab.png)
  <figcaption markdown="span">*Figure 217:* Dataset Tab</figcaption>
</figure>

5. Also in the **Chart Data Configuration** dialog, enter an expression to associate with each value in the data source. For a Pie 3D chart, three expressions can be entered: `key`, `value`, and `label`.
    - **Key expression** identifies a slice of the chart. Each key expression must be a unique. Any repeated key simply overwrites the duplicate key. A key can never be `null`.
    - **Value expression** specifies the numeric value of the key.
    - **Label expression** specifies the label of a pie chart slice. This is the key expression by default.

Next to each field, click the![](../../assets/content/resources/images/dotdotdot-button.png) button. Enter the following:

**Value**: `$F{orders}`

**Label**:`$F{shipcountry}`

**Key**: `$F{shipcountry}`

6. Click **Finish**.
7. Save your report, and preview it to see the result.

<figure markdown="span">
  ![](../../assets/content/resources/images/3D-Pie-final.png)
  <figcaption markdown="span">*Figure 218:* Final Chart</figcaption>
</figure>

In this chart, each slice represents a country and the shipping total for that country.
