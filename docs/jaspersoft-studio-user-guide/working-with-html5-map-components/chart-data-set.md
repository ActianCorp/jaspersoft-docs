# Chart Data Set

While the map data set contains geographic localization information, the chart data set contains the business logic information. HTML5 Maps can also be used as charts, you can display information over the map to get an accurate data visualization. For instance, you can display population density, temperatures, weather information for a given region, statistics of social phenomena such as people migrations, the distribution of various resources..

The two sets of data, map data and chart data are generated independently of each other. You can use both of them in the same map element. The data can be joined by using a field or column with common values in both Map and Chart data sets.

This section describes:

- Retrieving Chart Data
- Joining Data Using the Default hc-key Field
- Configuring Chart Data of the Map
- Joining Data Using a Pair of Related Fields
- Rendering a Subregion of the Map
- Creating a Hyperlink
- Zooming in the Map
- Adding Map Navigation Control

## Retrieving Chart Data

**To retrieve the chart data**

1. In the Outline view, right-click the report name and select **Dataset and Query**.
2. Choose Sample DB from the data adapters list in the upper-left corner and enter the SQL query in the query panel, for example:

| <code>SELECT &quot;hc-key&quot;, &quot;hc&#95;a2&quot; , &quot;name&quot; ,&quot;region&quot; , &quot;x&quot;, &quot;y&quot;, &quot;value&quot; FROM (VALUES (&#x27;us-al&#x27;, &#x27;AL&#x27;, &#x27;Alabama&#x27;, &#x27;South&#x27;, 6, 7, 4849377), (&#x27;us-ak&#x27;, &#x27;AK&#x27;, &#x27;Alaska&#x27;, &#x27;West&#x27;, 0, 0, 737732), (&#x27;us-az&#x27;, &#x27;AZ&#x27;, &#x27;Arizona&#x27;, &#x27;West&#x27;, 5, 3, 6745408), (&#x27;us-ar&#x27;, &#x27;AR&#x27;, &#x27;Arkansas&#x27;, &#x27;South&#x27;, 5, 6, 2994079), (&#x27;us-ca&#x27;, &#x27;CA&#x27;, &#x27;California&#x27;, &#x27;West&#x27;, 5, 2, 39250017), (&#x27;us-co&#x27;, &#x27;CO&#x27;, &#x27;Colorado&#x27;, &#x27;West&#x27;, 4, 3, 5540545), (&#x27;us-ct&#x27;, &#x27;CT&#x27;, &#x27;Connecticut&#x27;, &#x27;Northeast&#x27;, 3, 11, 3596677), (&#x27;us-de&#x27;, &#x27;DE&#x27;, &#x27;Delaware&#x27;, &#x27;South&#x27;, 4, 9, 935614), (&#x27;us-dc&#x27;, &#x27;DC&#x27;, &#x27;District of Columbia&#x27;, &#x27;South&#x27;, 4, 10, 7288000), (&#x27;us-fl&#x27;, &#x27;FL&#x27;, &#x27;Florida&#x27;, &#x27;South&#x27;, 8, 8, 20612439), (&#x27;us-ga&#x27;, &#x27;GA&#x27;, &#x27;Georgia&#x27;, &#x27;South&#x27;, 7, 8, 10310371), (&#x27;us-hi&#x27;, &#x27;HI&#x27;, &#x27;Hawaii&#x27;, &#x27;West&#x27;, 8, 0, 1419561), (&#x27;us-id&#x27;, &#x27;ID&#x27;, &#x27;Idaho&#x27;, &#x27;West&#x27;, 3, 2, 1634464), (&#x27;us-il&#x27;, &#x27;IL&#x27;, &#x27;Illinois&#x27;, &#x27;Midwest&#x27;, 3, 6, 12801539), (&#x27;us-in&#x27;, &#x27;IN&#x27;, &#x27;Indiana&#x27;, &#x27;Midwest&#x27;, 3, 7, 6596855), (&#x27;us-ia&#x27;, &#x27;IA&#x27;, &#x27;Iowa&#x27;, &#x27;Midwest&#x27;, 3, 5, 3107126), (&#x27;us-ks&#x27;, &#x27;KS&#x27;, &#x27;Kansas&#x27;, &#x27;Midwest&#x27;, 5, 5, 2904021), (&#x27;us-ky&#x27;, &#x27;KY&#x27;, &#x27;Kentucky&#x27;, &#x27;South&#x27;, 4, 6, 4413457), (&#x27;us-la&#x27;, &#x27;LA&#x27;, &#x27;Louisiana&#x27;, &#x27;South&#x27;, 6, 5, 4649676), (&#x27;us-me&#x27;, &#x27;ME&#x27;, &#x27;Maine&#x27;, &#x27;Northeast&#x27;, 0, 11, 1330089), (&#x27;us-md&#x27;, &#x27;MD&#x27;, &#x27;Maryland&#x27;, &#x27;South&#x27;, 4, 8, 6016447), (&#x27;us-ma&#x27;, &#x27;MA&#x27;, &#x27;Massachusetts&#x27;, &#x27;Northeast&#x27;, 2, 10, 6811779), (&#x27;us-mi&#x27;, &#x27;MI&#x27;, &#x27;Michigan&#x27;, &#x27;Midwest&#x27;, 2, 7, 9928301), (&#x27;us-mn&#x27;, &#x27;MN&#x27;, &#x27;Minnesota&#x27;, &#x27;Midwest&#x27;, 2, 4, 5519952), (&#x27;us-ms&#x27;, &#x27;MS&#x27;, &#x27;Mississippi&#x27;, &#x27;South&#x27;, 6, 6, 2984926), (&#x27;us-mo&#x27;, &#x27;MO&#x27;, &#x27;Missouri&#x27;, &#x27;Midwest&#x27;, 4, 5, 6093000), (&#x27;us-mt&#x27;, &#x27;MT&#x27;, &#x27;Montana&#x27;, &#x27;West&#x27;, 2, 2, 1023579), (&#x27;us-ne&#x27;, &#x27;NE&#x27;, &#x27;Nebraska&#x27;, &#x27;Midwest&#x27;, 4, 4, 1881503), (&#x27;us-nv&#x27;, &#x27;NV&#x27;, &#x27;Nevada&#x27;, &#x27;West&#x27;, 4, 2, 2839099), (&#x27;us-nh&#x27;, &#x27;NH&#x27;, &#x27;New Hampshire&#x27;, &#x27;Northeast&#x27;, 1, 11, 1326813), (&#x27;us-nj&#x27;, &#x27;NJ&#x27;, &#x27;New Jersey&#x27;, &#x27;Northeast&#x27;, 3, 10, 8944469), (&#x27;us-nm&#x27;, &#x27;NM&#x27;, &#x27;New Mexico&#x27;, &#x27;West&#x27;, 6, 3, 2085572), (&#x27;us-ny&#x27;, &#x27;NY&#x27;, &#x27;New York&#x27;, &#x27;Northeast&#x27;, 2, 9, 19745289), (&#x27;us-nc&#x27;, &#x27;NC&#x27;, &#x27;North Carolina&#x27;, &#x27;South&#x27;, 5, 9, 10146788), (&#x27;us-nd&#x27;, &#x27;ND&#x27;, &#x27;North Dakota&#x27;, &#x27;Midwest&#x27;, 2, 3, 739482), (&#x27;us-oh&#x27;, &#x27;OH&#x27;, &#x27;Ohio&#x27;, &#x27;Midwest&#x27;, 3, 8, 11614373), (&#x27;us-ok&#x27;, &#x27;OK&#x27;, &#x27;Oklahoma&#x27;, &#x27;South&#x27;, 6, 4, 3878051), (&#x27;us-or&#x27;, &#x27;OR&#x27;, &#x27;Oregon&#x27;, &#x27;West&#x27;, 4, 1, 3970239), (&#x27;us-pa&#x27;, &#x27;PA&#x27;, &#x27;Pennsylvania&#x27;, &#x27;Northeast&#x27;, 3, 9, 12784227), (&#x27;us-ri&#x27;, &#x27;RI&#x27;, &#x27;Rhode Island&#x27;, &#x27;Northeast&#x27;, 2, 11, 1055173), (&#x27;us-sc&#x27;, &#x27;SC&#x27;, &#x27;South Carolina&#x27;, &#x27;South&#x27;, 6, 8, 4832482), (&#x27;us-sd&#x27;, &#x27;SD&#x27;, &#x27;South Dakota&#x27;, &#x27;Midwest&#x27;, 3, 4, 853175), (&#x27;us-tn&#x27;, &#x27;TN&#x27;, &#x27;Tennessee&#x27;, &#x27;South&#x27;, 5, 7, 6651194), (&#x27;us-tx&#x27;, &#x27;TX&#x27;, &#x27;Texas&#x27;, &#x27;South&#x27;, 7, 4, 27862596), (&#x27;us-ut&#x27;, &#x27;UT&#x27;, &#x27;Utah&#x27;, &#x27;West&#x27;, 5, 4, 2942902), (&#x27;us-vt&#x27;, &#x27;VT&#x27;, &#x27;Vermont&#x27;, &#x27;Northeast&#x27;, 1, 10, 626011), (&#x27;us-va&#x27;, &#x27;VA&#x27;, &#x27;Virginia&#x27;, &#x27;South&#x27;, 5, 8, 8411808), (&#x27;us-wa&#x27;, &#x27;WA&#x27;, &#x27;Washington&#x27;, &#x27;West&#x27;, 2, 1, 7288000), (&#x27;us-wv&#x27;, &#x27;WV&#x27;, &#x27;West Virginia&#x27;, &#x27;South&#x27;, 4, 7, 1850326), (&#x27;us-wi&#x27;, &#x27;WI&#x27;, &#x27;Wisconsin&#x27;, &#x27;Midwest&#x27;, 2, 5, 5778708), (&#x27;us-wy&#x27;, &#x27;WY&#x27;, &#x27;Wyoming&#x27;, &#x27;West&#x27;, 3, 3, 584153) ) s(&quot;hc-key&quot;, &quot;hc&#95;a2&quot; , &quot;name&quot; ,&quot;region&quot; , &quot;x&quot;, &quot;y&quot;, &quot;value&quot;) ORDER BY &quot;region&quot;</code> |
|---|

3\. Click **Read Fields** and then click OK.

Now the chart data is prepared, and the "value" field represents the population of each state as reported in 2016. You can represent these population values on the map either by using associated colors, data labels, or tooltips.

The three fields that contain common values with the GeoJSON map data are "hc-key", "hc_a2" and "name". Both "hc-key" and "name" correspond to the similar named fields in the GeoJSON file, and "hc_a2" corresponds to hc-a2 GeoJSON field. The following shows the joining process:

- If a field named `hc-key` is present in the chart data, then by default, it associates with the `hc-key` field in the GeoJSON map data, and there is no need to set the `plotOptions.map.joinBy` property.
- If there is no `hc-key` field, or if you prefer to use another field to join data, then there are two possibilities:
    - If the chart data field has the same name as the GeoJSON map data field (for this example, the common field is "name"), then we need to set the `plotOptions.map.joinBy` property with the following common field name:
        `plotOptions.map.joinBy = "name"`
    - If the related fields of chart data and GeoJSON map data have different names (for this example, "hc_a2" and "hc-a2"), then we need to set the `plotOptions.map.joinBy` property with an array containingnthe two field names (starting with the GeoJSON field name):
        `plotOptions.map.joinBy = Arrays.asList("hc-a2","hc_a2")`

## Joining Data Using the Default hc-key Field

1. Right-click the map and select the **Edit Map properties**. The HTML5 Map Edit Dialog is displayed.
2. Select **Data Configuration** &gt; **Data**. For this example, use the following values.
    - **Entity Expression**: `$F{hc-key}`
    - **Value Expression**: `$F{value}`
3. Click the **Switch to advanced configuration**.

| ![](../images/html5-maps-advanced-config-90e983.png) |
|---|
| *Figure 335: Advanced Configuration for Map* |

4. If there is no hc-key under Measures, click **Add** and follow step 4 to step 11 to add the hc-key value for each chart data point. Enter the following values:
    - **Name**: `hc-key`
    - Select the **Hidden** checkbox
    - **Label Expression**: `$F{hc-key}`
    - **Calculation**: Nothing
    - **Value Expression**: `$F{hc-key}`
    - **Value Class Name**: `java.lang.String`

| ![](../images/html5-map-measure-c93af6.png) |
|---|
| *Figure 336: Adding Measure Values* |

5. Click OK.
6. Under Measures, select Measure1 and click **Modify**.
7. Click the **Advanced Properties** tab and click **Add**. The Edit Property dialog is displayed.
8. Set the following values:
    - **Contributor**: `SeriesItemProperty`
    - **Property Name**: `hc-key`
9. Select the **Use Measure Value** and then select the `hc-key` from the dropdown list.

| ![](../images/jss-html5-map-hc-key-03d067.png) |
|---|
| *Figure 337: Selecting Use Measure Value* |

10. Click OK.
11. Click OK again.
12. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the preview.

| ![](../images/jss-html5-map-data-displayed-1d20fe.png) |
|---|
| *Figure 338: Map with Chart Data* |

You can see that the color of the map has been changed. This is because when you link the chart data to the map, the **Color Axis** property takes precedence over the **Color by Point** property.

## Configuring Chart Data of the Map

You can configure chart data of the map using the Map Formatting tab in the HTML5 Map Edit Dialog.

1. To add a subtitle to an HTML5 map, right-click the map and select the **Edit Map properties**. The HTML5 Map Edit Dialog is displayed.
    1. Click the **Map Formatting** tab.
    1. Select the **Subtitle** section and enter your subtitle in the Subtitle text box. For this example, enter the following:
        - **•** **Subtitle**: `- population map -`
2. Select the **Colors** section and set the following:
    - **Min**: `0`
    - **Max**: `40000000`
    - **Tick Interval**: `10000000`
    - **Min Color**: `#88FCEF`
    - **Max Color**: `#2E0EE6`
3. To configure a map legend for adding quantitative information, select the **Legend** section and set the following. For example:
    - **Show Legend**: `true`
    - **Background Color**: `#FFFFFF`
4. Select the **Tooltip** section and set **Show Tooltip** to true.
5. To add `hc_a2` value for each chart data point, on the Data Configuration tab, click **Switch to advanced configuration**.
6. In the Measures section, click **Add**. The Measure dialog is displayed.
    1. Enter the following values:
        - **•** **Name**: `hc_a2`
        - **•** Select the **Hidden** checkbox
        - **•** **Label Expression**: `$F{hc_a2}`
        - **•** **Calculation**: Nothing
        - **•** **Value Expression**: `$F{hc_a2}`
        - **•** **Value Class Name**: `java.lang.String`
    1. Click OK.
    1. Under Measures, select Measure1 and click **Modify**.
    1. Click the **Advanced Properties** tab and click **Add**. The Edit Property dialog is displayed.
    1. Set the following values:
        - **•** **Contributor**: `SeriesItemProperty`
        - **•** **Property Name**: `hc_a2`
        - **•** Select the **Use Measure Value** and then select `hc_a2` from the dropdown list.
7. In the **Plot Options** section, select **Data Labels** and set the following:
    - **Enabled**: `true`
    - **Format**: `{point.hc_a2}`
8. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the preview.

| ![](../images/jss-html5-map-properties-9805da.png) |
|---|
| *Figure 339: Map with Configured Chart Data* |

## Joining Data Using a Pair of Related Fields

If chart data does not provide a hc-key field and has another field such as hc_a2, that uniquely identifies the state or sub-region, then you can use a pair of related fields to join the data. The following example shows you how to join data using a pair of related fields.

1. In the **Plot Options** section in the HTML5 Map Edit Dialog, set the following expression for the **Join By** property:
    `Arrays.asList("hc-a2","hc_a2")`

| ![](../images/note-icon-ns-e85f88.png) | In the join expression, always start with the name of the field in the GeoJSON map data (that is "hc-a2"). |
|---|---|

2. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the preview. You can see that the data is correctly mapped and the map remains the same.

| ![](../images/jss-html5-map-join-2172df.png) |
|---|
| *Figure 340: Joining by hc-a2 and hc_a2 Fields* |

## Rendering a Subregion of the Map

You can render a subregion by providing the chart data for that specific subregion. The following example shows how to render a subregion depending on a set of conditions.

1. In the HTML5 Map Edit dialog, under **Measures**, select Measure1 and click **Modify**. The Measure dialog is displayed.
2. Click ![](../images/jss-icon-edit-d91238.png) to open the Expression Editor for **Value Expression**. For this example, enter the following expression:
    `$F{region}.startsWith("W") ? $F{value}: null`
    This expression defines the data for the West region of the United States.
3. Click **Finish**.
4. On the **Map Formatting** tab, select the **Plot Options** section and set **Render All Areas** to false.
5. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the preview.

| ![](../images/jss-html5-map-western-region-342967.png) |
|---|
| *Figure 341: Displaying Data for the West Region of the United States* |

In case you provide null for the **Value Expression** and set the inner borders visible and the **Render All Areas** to false, the map looks like this:

| ![](../images/jss-html5-map-transparent-0fe004.png) |
|---|
| *Figure 342: Setting Value Expression to Null* |

## Creating a Hyperlink

The HTML5 map component also supports hyperlinks. You need to create a hidden measure to associate a hyperlink with every state on the map.

**To create a hyperlink**

1. Change the expression of **Value Expression** back to `$F{value}`.
2. Under Measures, click **Add** to add a new hidden measure and enter the following information:
    - **Name**: `linkName`
    - Select the **Hidden** checkbox.
    - **Label Expression**: `$F{name}`
    - **Calculation**: `Nothing`
    - **Value Expression**: `"https://en.wikipedia.org/wiki/" +$F{name}`
    - **Value Class Name**: `java.lang.String`
3. Click OK.
4. Select Measure1 and click Modify.
5. Click Edit Hyperlink. The **Edit Hyperlink Information** dialog is displayed.
6. Enter the following information:
    - Select **Use Hyperlink** checkbox.
    - **Hyperlink Target**: `Blank`
    - Hyperlink Type: `Reference`
    - Select **Use Measure Value** and then select `linkName` from the list.
7. Click OK.
8. Click OK again.
9. Preview the map. In the HTML Preview, click the state to open the associated wiki page for that state.

| ![](../images/jss-html5-map-hyperlink-6ce000.png) |
|---|
| *Figure 343: Map with Hyperlinks* |

## Zooming in the Map

**To Zoom in the map**

1. On the Map Formatting tab, select the Map section and enter the following information:
    **Zoom Type**: `xy`

| ![](../images/note-icon-ns-e85f88.png) | Because the HTML5 maps are two-dimensional, setting the **Zoom Type** to ‘x’ or ‘y’ generates only proportional responses. For instance, if Zoom Type is set to ‘x’ only, the ‘y’ dimension cannot grow beyond the y-axis bounds, it enlarges with a small fraction. As a consequence, the ‘x’ dimension enlarges proportionally with the same fraction. |
|---|---|

2. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the preview.
3. In the preview pane, drag the mouse over a map to zoom in.

| ![](../images/jss-html5-map-zoom-in-04d3a9.png) |
|---|
| *Figure 344: Zoomed Region of a Map* |

The zoomed region is magnified. You can also reset the map dimensions to their initial values by clicking the **Reset zoom** button in the upper-right corner of the Preview window.

## Adding Map Navigation Control

You can add the map navigation control for zoom in and zoom out. To do so:

1. In the **Map Formatting** tab, click **Show Advanced Properties**.
2. Click the **mapNavigation** node to expand it.
3. Set the enabled property to true.
4. Click ![](../images/jss-icon-html5-refresh-preview-688d39.png) to refresh the Preview.

| ![](../images/jss-html5-map-navigation-1d2e30.png) |
|---|
| *Figure 345: Map Navigation Control for Zoom in or Zoom out* |

The map navigation control button is added on the upper-left corner in the Preview window; you can click the "+" or "-" button to zoom in or zoom out the map.
