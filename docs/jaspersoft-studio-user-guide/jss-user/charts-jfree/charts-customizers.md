---
title: "Chart Customizers"
---

# Chart Customizers

Chart customizers are Java classes that change the appearance of charts. Chart customizers let you implement JFreeChart functionality that has not been directly included in JasperReports. For example, you can use chart customizer classes to change the shape of the legend icons in a chart or change the colors or pattern of the bars in a bar chart.

Jaspersoft Studio provides a simple UI for applying chart customizers. This includes a number of out-of-the-box customizers for common configurations as well as a mechanism to let you add your own customizers to the UI. In addition, if you create a configurable customizer, that is, a customizer that lets the user set values in the report rather than hard-coding them, you can create a user interface for it using a JSON file.

## Using Chart Customizers

### Adding a Chart Customizer to a Chart

To apply an existing customizer to a chart:

1. Select your chart in **Design** view.
2. On the **Chart** tab of the **Properties** view, click **Add** next to the **Chart Customizers** section.

The **Select the newChart Customizer** dialog is displayed. By default, only chart customizers that support your current chart type are shown.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-chart-customizer-select.png)
  <figcaption markdown="span">*Figure 226:* Chart customizer selection dialog</figcaption>
</figure>

3. Select a chart customizer from the list.

If the customizer is configurable and has a user interface, the **Next** button is available. Otherwise, the **Finish** button is available.

4. Click **Next** if it is available.

The user interface for the customizer is displayed. For example, the interface for **Legend Shape** is shown below.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-chart-customizer-json-ui.png)
  <figcaption markdown="span">*Figure 227:* User interface for a chart customizer</figcaption>
</figure>

5. Fill in the properties as prompted by the user interface. For example, the following values for **Legend Shape** change the legend to a circle:
    - **Apply to**: All Items
    - **Shape Type**: Ellipse
    - **Width**: 10
    - **Height**: 10
6. Click **Finish**.

The customizer selection dialog is closed and the customizer is applied to your chart. Click **Preview** to view your chart.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-chart-customizers-legend-shape-result.png)
  <figcaption markdown="span">*Figure 228:* Result of chart customizer</figcaption>
</figure>

### Adding a Customizer to a Chart in Earlier Versions of Jaspersoft Studio

You can add a customizer to a chart in an earlier version of Jaspersoft Studio using advanced properties. You cannot add more than one customizer and the customizer cannot be configurable. For more information about creating a customizer jar, see [Creating a Chart Customizer](#creating-customizer):

1. Add the customizer jar to your classpath.
2. Select the chart in **Design** view.
3. In the **Advanced** tab of the **Properties** view, click **…** next to **Common Chart Properties >Customizer Class**.

The **Open Type** dialog is displayed.

4. Enter the name of your class in the **Open Type** dialog and click **OK**.

## <a id="creating-customizer"></a>Creating a Chart Customizer

To create a chart customizer, you must extend or implement `JRAbstractChartCustomizer`, which defines a `customize` method that takes a JFreeChart object and a JasperReports chart object as parameters. The `customize` method lets you access the settings for a chart. You can also create configurable chart customizers.

JasperReports Library provides customizer classes that extend `JRAbstractChartCustomizer`, which you can use for your chart customizers. To see the available customizer classes, see the Javadoc for the JasperReports Library API. You can also download the JasperReports Library source and look at the samples in the `demo/samples/chartcustomizer` directory.

Jaspersoft Studio uses a JSON descriptor format to register certain components and optionally create a UI for the component. This framework is used for JFreeChart customizers as well as being used internally.

### Example of Creating a Customizer Class

The following example shows a customizer, `RangeAxisCustomizerSample`, and a JSON file for the user interface. This example allows the user to set the maximum and minimum values on the X and Y axis and to set the interval for the ticks on the Y axis.

To use this customizer in a report:

1. Create and compile the customizer and add the jar to your classpath. For information about compiling your files with Jaspersoft Studio and Eclipse, see [Working with Java in Eclipse](../java-perspective-in-eclipse.md).
2. Create a JSON file that references your customizer and defines its UI.
3. Add the JSON file to the Jaspersoft Studio user interface.

**To create the example customizer class**

A customizer class takes two arguments, a JFreeChart and a JasperReports Chart object. The `RangeAxisCustomizerSample` customizer extends the `AbstractAxisCustomizer` class, which is an extension of `JRAbstractChartCustomizer` for working with axis properties. `AbstractAxisCustomizer` exposes three constants for a chart axis: the minimum and maximum values on the Y axis and the spacing of the ticks on the Y-axis display:

**Constants in the AbstractAxisCustomizer class**

|   |
| --- |
| <code>public static final String PROPERTY&#95;MIN&#95;VALUE = "minValue";<br>public static final String PROPERTY&#95;MAX&#95;VALUE = "maxValue";<br>public static final String PROPERTY&#95;TICK&#95;UNIT = "tickUnit";</code> |

A chart customizer defines a `customize` method that takes a JFreeChart object and a JRChart object. The customize method can access chart settings and change them. During report execution, JasperReports calls the `customize` method for the chart and applies the settings, along with the settings from the JSON file. `RangeAxisCustomizerSample` is as shown below.

**RangeAxisCustomizerSample**

|   |
| --- |
| <code>package com.jaspersoft.studio.sample.customizer;<br><br>import org.jfree.chart.JFreeChart;<br>import org.jfree.chart.axis.NumberAxis;<br>import org.jfree.chart.axis.ValueAxis;<br>import org.jfree.chart.plot.CategoryPlot;<br>import org.jfree.chart.plot.XYPlot;<br><br>import net.sf.jasperreports.customizers.axis.AbstractAxisCustomizer;<br>import net.sf.jasperreports.engine.JRChart;<br><br>/&#42;&#42;<br>&nbsp;&#42; Customizer to define the minimum and maximum value of the domain axis, works for<br>&nbsp;&#42; XY plot<br>&nbsp;&#42;/<br>public class RangeAxisCustomizerSample extends AbstractAxisCustomizer<br>&#123;<br>	@Override<br>	public void customize&#40;JFreeChart jfc, JRChart jrc&#41;<br>	&#123;<br>		ValueAxis valueAxis = null;<br><br>		if &#40;&#40;jfc.getPlot&#40;&#41; instanceof XYPlot&#41;&#41;<br>		&#123;<br>			valueAxis = jfc.getXYPlot&#40;&#41;.getRangeAxis&#40;&#41;;<br>		&#125;<br>		else if &#40;jfc.getPlot&#40;&#41; instanceof CategoryPlot&#41;<br>		&#123;<br>			valueAxis = jfc.getCategoryPlot&#40;&#41;.getRangeAxis&#40;&#41;;<br>		&#125;<br><br>		if &#40;valueAxis &#33;= null&#41;<br>		&#123;<br>		configValueAxis&#40;valueAxis, PROPERTY&#95;MIN&#95;VALUE, PROPERTY&#95;MAX&#95;VALUE&#41;;<br><br>		if &#40;valueAxis instanceof NumberAxis&#41;<br>		&#123;<br>			configNumberAxis&#40;&#40;NumberAxis&#41;valueAxis, PROPERTY&#95;TICK&#95;UNIT&#41;;<br>		&#125;<br>		&#125;<br>	&#125;<br>&#125;</code> |

**Example of a JSON file for the user interface**

The following JSON file lets the user enter values for the configurable properties in RangeAxisCustomizerSample. The JSON file uses the generic framework for the Jaspersoft Studio user interface.

|   |
| --- |
| <code>&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58; "Range Axis Range and Tick - Sample",<br>&nbsp;&nbsp;&nbsp;&nbsp;"description"&#58; "Customizer to set the range for the axes and the tick spacing for an axis chart.",<br>&nbsp;&nbsp;&nbsp;&nbsp;"customizerClass"&#58; "com.jaspersoft.studio.sample.customizer.RangeAxisCustomizerSample",<br>&nbsp;&nbsp;&nbsp;&nbsp;"supportedPlot"&#58; &#91;"13","14","15"&#93;,<br>&nbsp;&nbsp;&nbsp;&nbsp;"sections"&#58; &#91;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"name"&#58; "Customizer configuration",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"expandable"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"properties"&#58; &#91;<br>				&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"name"&#58; "minValue",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58; "Range Min",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"description"&#58; "The minimum value on the axis",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"mandatory"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"readOnly"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"type"&#58; "double"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"name"&#58; "maxValue",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58; "Range Max",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"description"&#58; "The maximum value on the axis",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"mandatory"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"readOnly"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"type"&#58; "double"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"name"&#58; "tickUnit",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58; "Distance",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"description"&#58; "The space between ticks.",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"mandatory"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"defaultValue"&#58; "1",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"readOnly"&#58; false,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"type"&#58; "double"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#125;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#93;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#125;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#93;<br>&#125;</code> |

A JSON file for a chart customizer has the following members:

- `label`: Name for the customizer in the chart customizer selection dialog.
- `description`: Text that appears on hover.
- `customizerClass`: Full class name of your customizer.
- `supportedPlot`: Array of chart types supported by the customizer. Chart types are designated by a numeric code, shown in the following table.

**Chart Codes for supportedPlot in JSON Files**

| Chart Type | Code in JasperReports |
| --- | --- |
| CHART_TYPE_AREA | 1 |
| CHART_TYPE_BAR3D | 2 |
| CHART_TYPE_BAR | 3 |
| CHART_TYPE_BUBBLE | 4 |
| CHART_TYPE_CANDLESTICK | 5 |
| CHART_TYPE_HIGHLOW | 6 |
| CHART_TYPE_LINE | 7 |
| CHART_TYPE_PIE3D | 8 |
| CHART_TYPE_PIE | 9 |
| CHART_TYPE_SCATTER | 10 |
| CHART_TYPE_STACKEDBAR3D | 11 |
| CHART_TYPE_STACKEDBAR | 12 |
| CHART_TYPE_XYAREA | 13 |
| CHART_TYPE_XYBAR | 14 |
| CHART_TYPE_XYLINE | 15 |
| CHART_TYPE_TIMESERIES | 16 |
| CHART_TYPE_METER | 17 |
| CHART_TYPE_THERMOMETER | 18 |
| CHART_TYPE_MULTI_AXIS | 19 |
| CHART_TYPE_STACKEDAREA | 20 |
| CHART_TYPE_GANTT | 21 |

- `sections`: Property that controls the display of the user interface. Has the following attributes:
    - `name`: Name for the user interface dialog.
    - `expandable`: Boolean; for chart customizers, always set to `false`.
    - `properties`: Attribute that contains sections to define each entry box in the user interface. Each entry box has the following attributes:

`name`: Name of the argument to pass to the customizer class.

`label`: Name that appears in the user interface.

`description`: Tooltip that appears on hover.

`mandatory`: Boolean. When true, the property is required. When false, the property is optional.

`readOnly`: Sets attribute as read-only. Not used for chart customizers.

`type`: Type of the attribute, as expected by the customizer class.

`defaultValue` (optional): Default value for an optional property.

!!! note "Note"

    To add a non-configurable customizer, use an empty list for the properties. For example:

    ```
      "sections": [
            {
                "name": "Customizer configuration",
                "expandable": false,
                "properties": []
            }
        ]
    ```

**To add a JSON UI definition file to the Report Designer**

1. Select **Window > Preferences** (**Eclipse > Preferences** on Mac).
2. In the **Preferences** dialog, select **Jaspersoft Studio > Report Designer > Chart Customizers**.
3. Click **Add**.
4. In the **Select Destination** dialog, browse to the location of your JSON file.
5. Click **OK**.
6. Click **OK** again to close the **Preferences** dialog.
