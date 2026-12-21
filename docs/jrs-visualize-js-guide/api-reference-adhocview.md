# API Reference - adhocView

The `adhocView` function displays an Ad Hoc view that allows users to interact with tables, crosstabs, and charts in the target container.

As of JasperReports Server 7.0, Visualize.js can render interactive Ad Hoc views in your web apps. In Visualize.js, only the table, crosstab, or chart of the Ad Hoc view is displayed, not the fields or filter panels. The server generates the user interface (UI) of an Ad Hoc view. You can also customize the appearance and behavior of the Ad Hoc view by accessing hyperlinks and setting event listeners.

This chapter contains the following sections:

- Ad Hoc View Properties
- Ad Hoc View Functions
- Ad Hoc View Data Structure
- Rendering an Ad Hoc View
- Getting the Embed Code of an Ad Hoc View
- Setting the Visualization Type
- Setting Ad Hoc View Filters
- Accessing Ad Hoc View Hyperlinks

## Ad Hoc View Properties

The properties structure passed to the `adhocView` function determines the view to be displayed and its initial state. It is defined as follows:

| <code>{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Url to JRS instance.&quot;</code> |
|---|
| <code>}, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Report resource URI.&quot;, &quot;pattern&quot;: &quot;^/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;-+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+(/&#91;^/~!#&#92;&#92;$%&#124;&#92;&#92;s`@&amp;&#42;()+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+)&#42;$&quot; }, &quot;container&quot;: { &quot;oneOf&quot;: &#91; { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot;: true, &quot;description&quot;: &quot;DOM element to render report to&quot; }, { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;CSS selector for container to render report to.&quot; } &#93; }, &quot;autoresize&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Automatically resize Ad Hoc View on browser window resize&quot;, &quot;default&quot;: true }, &quot;canvas&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;type&quot; :{ &quot;description&quot;: &quot;Type of visualization&quot;, &quot;enum&quot;: &#91; &quot;Table&quot;, &quot;Crosstab&quot;, &quot;Bar&quot;, &quot;Column&quot;, &quot;Line&quot;, &quot;Area&quot;, &quot;Spline&quot;, &quot;AreaSpline&quot;, &quot;StackedBar&quot;, &quot;StackedColumn&quot;, &quot;StackedLine&quot;, &quot;StackedArea&quot;, &quot;StackedSpline&quot;, &quot;StackedAreaSpline&quot;, &quot;StackedPercentBar&quot;, &quot;StackedPercentColumn&quot;, &quot;StackedPercentLine&quot;, &quot;StackedPercentArea&quot;, &quot;StackedPercentSpline&quot;, &quot;StackedPercentAreaSpline&quot;, &quot;Pie&quot;, &quot;DualLevelPie&quot;, &quot;TimeSeriesLine&quot;, &quot;TimeSeriesArea&quot;, &quot;TimeSeriesSpline&quot;, &quot;TimeSeriesAreaSpline&quot;, &quot;ColumnLine&quot;, &quot;ColumnSpline&quot;, &quot;StackedColumnLine&quot;, &quot;StackedColumnSpline&quot;, &quot;MultiAxisLine&quot;, &quot;MultiAxisSpline&quot;, &quot;MultiAxisColumn&quot;, &quot;Scatter&quot;, &quot;Bubble&quot;, &quot;SpiderColumn&quot;, &quot;SpiderLine&quot;, &quot;SpiderArea&quot;,&quot;HeatMap&quot;, &quot;TimeSeriesHeatMap&quot;, &quot;SemiPie&quot;, &quot;DualMeasureTreeMap&quot;, &quot;TreeMap&quot;, &quot;OneParentTreeMap&quot; &#93; }, &quot;chart&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot;: false, &quot;description&quot;: &quot;Properties of Ad Hoc View&#x27;s chart&quot;, &quot;properties&quot;: {} } } }, &quot;linkOptions&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;adhocView&#x27;s parameters values&quot;, &quot;properties&quot;: { &quot;beforeRender&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process link - link element pairs.&quot; }, &quot;events&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Backbone-like events object to be applied to JR links&quot;, &quot;additionalProperties&quot; : true } } }, &quot;loadingOverlay&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable report loading overlay&quot;, &quot;default&quot;: true }, &quot;showTitle&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Option to show/hide Ad Hoc view title&quot;, &quot;default&quot;: true }, &quot;params&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Ad Hoc View&#x27;s parameters values&quot;, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;array&quot; } } }, &quot;required&quot;: &#91;&quot;server&quot;, &quot;resource&quot;&#93; }</code> |

## Ad Hoc View Functions

The `adhocView` function exposes the following functions:

| <code>/&#42;&#42; &#42; @param {Object} properties - Ad Hoc View properties &#42; @constructor &#42;/ function adhocView(properties){} //Special getters /&#42;&#42; &#42; Get any result after invoking run action &#42; @returns any data which supported by this bi component &#42;/ adhocView.prototype.data = function(){}; //Actions /&#42;&#42; &#42; Perform main action for bi component &#42; Callbacks will be attached to deferred object. &#42; &#42; @param {Function} callback - optional, invoked in case of successful run &#42; @param {Function} errorback - optional, invoked in case of failed run &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd &#42;/ adhocView.prototype.run = function(callback, errorback, always){}; /&#42;&#42; &#42; Render ADV to container, previously specified in property. &#42; Clean up all content of container before adding Ad Hoc View&#x27;s content &#42; @param {Function} callback - optional, invoked in case successful export &#42; @param {Function} errorback - optional, invoked in case of failed export &#42; @param {Function} always - optional, optional, invoked always &#42; @return {Deferred} dfd &#42;/ adhocView.prototype.render = function(callback, errorback, always){}; /&#42;&#42; &#42; Refresh ADV &#42; @param {Function} callback - optional, invoked in case of successful refresh &#42; @param {Function} errorback - optional, invoked in case of failed refresh &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ adhocView.prototype.refresh = function(callback, errorback, always){}; /&#42;&#42; &#42; Destroy ADV representation if any, leave only &#42; properties &#42; @param {Function} callback - optional, invoked in case of successful cleanup &#42; @param {Function} errorback - optional, invoked in case of failed cleanup &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ adhocView.prototype.destroy = function(callback, errorback, always){}; return adhocView;</code> |
|---|

## Ad Hoc View Data Structure

The data object of an `adhocView` contains metadata about the Ad Hoc view:

| <code>{ &quot;title&quot;: &quot;Ad Hoc View Data&quot;, &quot;description&quot;: &quot;A JSON Schema describing Ad Hoc View Data&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{</code> |
|---|
| <code>&quot;metadata&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Set of available parameters&quot;, &quot;properties&quot;: { &quot;availableVisualizationTypes&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;List of available visualization types, which can be setted as canvas.type&quot;, &quot;enum&quot;: &#91;&quot;Crosstab&quot;, &quot;Table&quot;, &quot;Column&quot;, &quot;StackedColumn&quot;, &quot;StackedPercentColumn&quot;, &quot;Bar&quot;, &quot;StackedBar&quot;, &quot;StackedPercentBar&quot;, &quot;SpiderColumn&quot;, &quot;Line&quot;, &quot;Spline&quot;, &quot;Area&quot;, &quot;StackedArea&quot;, &quot;StakeckedPrecentArea&quot;, &quot;AreaSpline&quot;, &quot;SpiderLine&quot;, &quot;SpiderArea&quot;, &quot;Pie&quot;, &quot;SemiPie&quot;, &quot;HeatMap&quot;&#93; }, &quot;inputParameters&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;List of available filters&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Unique id which can be used as filter name&quot; }, &quot;type&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Type of filter data&quot;, &quot;enum&quot;: &#91;&quot;boolean&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;integer&quot;, &quot;bigInteger&quot;, &quot;timestamp&quot;, &quot;float&quot;, &quot;bouble&quot;, &quot;bigDecimal&quot;, &quot;string&quot;, &quot;date&quot;, &quot;time&quot;&#93; } }, &quot;required&quot;: &#91;&quot;id&quot;&#93; } }, &quot;outputParameters&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;List of expected fields in hyperlink&quot; &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Name of field in hyperlink&quot; }, &quot;type&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Type of field data&quot;, &quot;enum&quot;: &#91;&quot;boolean&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;integer&quot;, &quot;bigInteger&quot;, &quot;timestamp&quot;, &quot;float&quot;, &quot;bouble&quot;, &quot;bigDecimal&quot;, &quot;string&quot;, &quot;date&quot;, &quot;time&quot;&#93; } }, &quot;required&quot;: &#91;&quot;id&quot;, &quot;type&quot;&#93; } } } }, }, &quot;required&quot;: &#91;&quot;metadata&quot;&#93; }</code> |

## Rendering an Ad Hoc View

As with reports and dashboards, Ad Hoc views run on the server and are rendered in a container on your page. First, you create an `adhocView` object and then set its properties. As with other objects, the resource property determines which Ad Hoc view to run, and the container property determines where it appears on your page.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot;, success: function() { console.log(&quot;rendered&quot;); }, error: function(e) { alert(e); } });</code> |
|---|

Ad Hoc views are displayed in Visualize.js in the same state they are saved on the server. Only the table, crosstab, or chart of an Ad Hoc view is rendered in Visualize.js, not the design elements. Visualize.js is intended to display data, not access the underlying data structures used to create the Ad Hoc view.

However, the rendering of an Ad Hoc view includes the ![](images/vz-icon-chartselector-cbc885.png) icon in the top left corner that allows users to switch between table, crosstab, and chart type. For example, if the Ad Hoc view appears as a table, the user can switch the view to a crosstab or chart. The user may also change the type of chart, though not all chart types work with the data in a given Ad Hoc view.

If you wish to disable the chart selector, specify the following property on the container:

| <code>#AdHocContainer .jr-mAdhoc-visualization-launcher.jr { display: none; }</code> |
|---|

| !!! note<br>    ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    Unlike a report that is meant to have a static layout and look the same every time it runs, an Ad Hoc view is more of a data exploration tool that users edit often and may save in an intermediate state. In order to have consistent results, you should design and save specific Ad Hoc views that are relevant to your visualize.js user, and not allow other users on the server to modify them.<br>!!! note<br>    Alternatively, you can use the dynamic nature of Ad Hoc views, for example to explicitly display the latest data visualization that has been designed and saved on the server. In this case, your Visualize.js app should label the container so that your users know the content of the view may change. |
|---|---|

In the following example, the adhocView object is created and initialized first, and then it runs and renders later on demand in the specified container.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, runImmediately: false }); ahv .run() .done(function() { this .container(&quot;#AdHocContainer&quot;) .render() .done(function() { console.log(&quot;rendered&quot;); }) .fail(function(e) { alert(e); }); }) .fail(function(e) { alert(e); });</code> |
|---|

Of course, you can add styles to change the size and placement of your Ad Hoc view container, as shown in the following CSS sample.

| <code>#AdHocContainer { width: 800px; height: 400px; padding-left: 50px; position: relative; }</code> |
|---|

There are two more functions to manage your Ad Hoc view. Refresh will update the rendered view, and destroy will remove it, leaving only the `adhocView` object with its properties set.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot; }); ahv.refresh(); ... ahv.destroy();</code> |
|---|

## Getting the Embed Code of an Ad Hoc View

As of JasperReports Server 7.9, the server can provide the code to embed any Ad Hoc view displayed in the Ad Hoc Editor. This lets you browse the repository, preview an Ad Hoc view, and get its basic embed code. You can paste this code directly in your application, and then edit it for your needs. You can also open the view's embed code in JSFiddle to see the effect of your edits in real time, then copy the final code from JSFiddle.

**To copy the embed code of an Ad Hoc view:**

1. Log into JasperReports Server and browse the repository to find the Ad Hoc view you want to embed.
2. Open the Ad Hoc view so that it is displayed in the server's Ad Hoc Editor.
3. Click the ![](images/js-viewer-icon-embedcode-16ccc9.png) icon in the menu bar to view the embed code. If this icon is not visible in the menu bar, click the ![](images/js-adhoc-icon-togglemode-d6add9.png) icon to toggle design mode first.
4. The Ad Hoc Embed Code dialog shows you the Visualize.js code and a preview of the view as it is currently saved. Select **Copy Code** to copy the entire code block to your clipboard. You can also highlight selected parts of the code and use Ctrl-C (Command-C on Mac OS), for example if you want only the main function.

| ![](images/js-adhoc-getembedcode-596e0a.png) |
|---|
| *Figure 3: The Embed Code of an Ad Hoc View* |

The code sample includes comments where you can enter credentials for authentication. You should also change the name of the container to match the one in your application.

5. Alternatively, select **Open in JSFiddle** to load the same code into a new Fiddle, an online JavaScript viewer and interactive editor. This lets you modify the JavaScript or HTML, and add CSS if desired, then see the results in real time.

As shown by the preview, Visualize.js displays the table, crosstab, or chart of the Ad Hoc views without any design elements such as data selection panel, layout band, or filter panel. Regardless of any changes you make in the Ad Hoc editor, Visualize.js always displays the latest saved version of an Ad Hoc view, as determined by the repository URL in the embed code.

When displayed through Visualize.js, an Ad Hoc view includes the ![](images/vz-icon-chartselector-cbc885.png) icon in the top left corner that allows users to switch between table, crosstab, and chart type, though not all chart types work with the data in a given Ad Hoc view. This selector changes the appearance of the Ad Hoc view in the user's current session, but the changes can't be saved. For every new session, Visualize.js displays the default appearance of the Ad Hoc view.

## Setting the Visualization Type

Visualize.js allows your code to also interact programmatically with the Ad Hoc view, to customize its appearance in response to other events or inputs. The following sections give examples of how to update the appearance of the Ad Hoc view through your code.

An Ad Hoc view has a default visualization type, either table, crosstab, or chart that is determined by its creator and saved in the repository. When you run and render an Ad Hoc view, your users will see the visualization type of the view as it was last saved. Through Visualize.js, you can change the visualization type, for example so that users first see a crosstab or a specific type of chart.

| !!! note<br>    ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    The same data can usually be displayed in tables, crosstabs, and charts, but it often appears slightly differently. Different charts require different data series, so not all chart types may be compatible with the data that is currently selected in the Ad Hoc view. Before changing the visualization type, you should make sure it is compatible with your Ad Hoc view. |
|---|---|

The following example shows how your code can set the visualization type by modifying the `canvas` object of your `adhocView` object during initialization.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot;, canvas: { type: &quot;Pie&quot; }, error: function(e) { alert(e); } });</code> |
|---|

You can also let the Ad Hoc view render with the default visualization and then change to a different the visualization type at a later time:

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot;, error: function(e) { alert(e); } }); ... ahv.canvas({ type: &quot;Crosstab&quot; }).run();</code> |
|---|

The available visualization types and charts are listed by the `type` property of the `canvas` object:

| <code>&quot;canvas&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;type&quot; :{ &quot;description&quot;: &quot;Type of visualization&quot;, &quot;enum&quot;: &#91; &quot;Table&quot;, &quot;Crosstab&quot;, &quot;Bar&quot;, &quot;Column&quot;, &quot;Line&quot;, &quot;Area&quot;, &quot;Spline&quot;, &quot;AreaSpline&quot;, &quot;StackedBar&quot;, &quot;StackedColumn&quot;, &quot;StackedLine&quot;, &quot;StackedArea&quot;, &quot;StackedSpline&quot;, &quot;StackedAreaSpline&quot;, &quot;StackedPercentBar&quot;, &quot;StackedPercentColumn&quot;, &quot;StackedPercentLine&quot;, &quot;StackedPercentArea&quot;, &quot;StackedPercentSpline&quot;, &quot;StackedPercentAreaSpline&quot;, &quot;Pie&quot;, &quot;DualLevelPie&quot;, &quot;TimeSeriesLine&quot;, &quot;TimeSeriesArea&quot;, &quot;TimeSeriesSpline&quot;, &quot;TimeSeriesAreaSpline&quot;, &quot;ColumnLine&quot;, &quot;ColumnSpline&quot;, &quot;StackedColumnLine&quot;, &quot;StackedColumnSpline&quot;, &quot;MultiAxisLine&quot;, &quot;MultiAxisSpline&quot;, &quot;MultiAxisColumn&quot;, &quot;Scatter&quot;, &quot;Bubble&quot;, &quot;SpiderColumn&quot;, &quot;SpiderLine&quot;, &quot;SpiderArea&quot;,&quot;HeatMap&quot;, &quot;TimeSeriesHeatMap&quot;, &quot;SemiPie&quot;, &quot;DualMeasureTreeMap&quot;, &quot;TreeMap&quot;, &quot;OneParentTreeMap&quot; &#93; },</code> |
|---|

## Setting Ad Hoc View Filters

Another way to interact programmatically with Ad Hoc views is to get and set any filters that are defined in the view. Note that unlike a report, the set of available filters in an Ad Hoc view may change if the view is modified on the server. Once an Ad Hoc view is rendered, your code should read the current filters and values before setting them.

As with reports and dashboards, filter values are called parameters and exposed through the `params` object. In the following example, the Country filter is known to be saved in the Ad Hoc view, so it can be set during initialization of the view, just before it is run and rendered.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot;, params: { Country: &#91;&quot;USA&quot;, &quot;Mexico&quot;, &quot;Canada&quot;&#93; }, error: function(e) { alert(e); } }); // read back parameter/filter values ahv.params(); // returns { Country: &#91;&quot;USA&quot;, &quot;Mexico&quot;, &quot;Canada&quot;&#93; } // if you know that filters won&#x27;t change, you can set new values ahv.params({ Country: &#91;&quot;Canada&quot;&#93; }).run();</code> |
|---|

You can use the `metadata.inputParameters` property of the `data` object to obtain the name and type of each current filter. The structure of the `metadata.inputParameters` is shown in Ad Hoc View Data Structure.

In the next example, the code requests the current filter values, processes them, and then uses the information about the current filters and values to set different values, in this case a different selection:

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, container: &quot;#AdHocContainer&quot;, error: function(e) { alert(e); } }); // read current paramter/filter names currentFilters = ahv.data().metadata.inputParameters; // read current parameter/filter values currentValues = ahv.params(); // returns { State: &#91;&quot;California&quot;, &quot;Oregon&quot;, &quot;Washington&quot;&#93; } // process current filters here // now set a new filter value ahv.params({ State: &#91;&quot;Oregon&quot;&#93; }).run();</code> |
|---|

## Accessing Ad Hoc View Hyperlinks

Hyperlinks, or simply links, are elements of the Ad Hoc view that your code can interact with. These are generally the contents of cells in a table, for example a field name in a column header or the value in a cell. As the user interacts with the Ad Hoc View, you can capture events on these elements such as clicks and then take action using the values of the element.

The elements that you can access are called `outputParameters`, and their structure is defined in the Ad Hoc View Data Structure. You can use the `metadata.outputParameters` property of the `data` object to obtain the name and type of each hyperlink.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot; container: &quot;#AdHocContainer&quot;, success: function () { console.log(ahv.data().metadata.outputParameters); // Expected fields in hyperlink } }); ahv.canvas({ type: &quot;Crosstab&quot; }).run();</code> |
|---|

Using the `linkOptions` properties, you can access the events on links, use the link values, and take other actions. The following example shows how to add a listener that displays link values in the console:

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&#95;AdHocView&quot;, linkOptions: { events: { click: function (el, link, defaultHandler, tableLink) { console.log(link); // prints the link data console.log(tableLink); // prints the table&#x27;s link data }, mouseover: function (el, link, defaultHandler, tableLink) {}, mouseenter: function (el, link, defaultHandler, tableLink) {}, mouseleave: function (el, link, defaultHandler, tableLink) {} } } });</code> |
|---|

You can use the `beforeRender` property of the `linkOptions` to modify the appearance of elements in the Ad Hoc view. In the following example, every element is printed to the log and given the same color, but you could implement logic to highlight high or low values based on other thresholds.

| <code>var ahv = v.adhocView({ resource: &quot;/public/Sample&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(function (pair) { console.log(pair.element); // prints html element reference console.log(pair.link); // prints link&#x27;s data related to current element pair.element.style.backgroundColor = &quot;lightblue&quot;; // set lightblue background color to each hyperlink }); } } });</code> |
|---|

The following structure defines what properties are available for values in an Ad Hoc table, also called an Ad Hoc hyperlink:

| <code>{ &quot;title&quot;: &quot;Adhoc Hyperlink&quot;, &quot;description&quot;: &quot;A JSON Schema describing embeddable adhoc hyperlink&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;Measures&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;An array of measure names&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Measure name&quot; } } }, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Key is name of field and value is value of it&quot; } }</code> |
|---|

The following structure defines what properties are available for the table element of an Ad Hoc view, also called an Ad Hoc Table hyperlink. In particular, this structure gives your code access to the rows, columns, groups, and aggregation information about the Ad Hoc table:

| <code>{ &quot;title&quot;: &quot;Extended Adhoc Hyperlink&quot;, &quot;description&quot;: &quot;An Extended JSON Schema describing embeddable adhoc hyperlink&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink id, reflected in corresponding attribute in DOM&quot; }, &quot;linkType&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink type&quot;, &quot;enum&quot;: &#91;&quot;HEADER&quot;, &quot;DATA&quot;, &quot;GROUP&#95;LABEL&quot;, &quot;GROUP&#95;TOTAL&quot;, &quot;GRAND&#95;TOTAL&quot;&#93; }, &quot;value&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink value, which is displayed to user&quot; }, &quot;column&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Map of aggregated information related to whole column&quot;, &quot;properties&quot;: { &quot;aggregatedFiledReferences&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Measure name&quot; } }, &quot;aggregationFormat&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Format which should be used to display aggregated values&quot; }, &quot;aggregationFormatId&quot; : { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Unique key of aggregation format&quot; }, &quot;aggregationType&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Type for aggregated value&quot; }, &quot;defaultFunctionName&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Default aggregation function name&quot; }, &quot;detailFieldReference&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Reference name to get more details of field&quot; }, &quot;dimension&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Dimension name&quot; }, &quot;field&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;field name&quot; }, &quot;firstLevelExpansion&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;&quot; }, &quot;format&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Format which should be used to display value&quot; }, &quot;formatId&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Unique format id&quot; }, &quot;functionName&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Name of aggregation function which is set by user&quot; }, &quot;hierarchicalName&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Field name in schema&quot; }, &quot;horizontalAlign&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Cell&#x27;s horizontal alignment&quot;, &quot;enum&quot;: &#91;&quot;Left&quot;, &quot;Center&quot;, &quot;Right&quot;&#93; }, &quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Reference name to get more details of field&quot; }, &quot;includeAll&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Identify that this is total value&quot; }, &quot;index&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Column index. Starts form 0&quot; }, &quot;initialValue&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Initial value of field&quot; }, &quot;kind&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;value type&quot;, &quot;enum&quot;: &#91;&quot;field&quot;, &quot;measure&quot;&#93; }, &quot;label&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Column label&quot; }, &quot;labelId&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Column label id&quot; }, &quot;reference&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Reference name to get more details of field&quot; }, &quot;showSummary&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Show totals for column&quot; }, &quot;timeBalanceFunctionName&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Time balance function name&quot; }, &quot;type&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;type for value&quot; }, &quot;value&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;raw value, which should be formatted&quot; }, &quot;width&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Column width&quot; } } }, &quot;group&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Grouping sequence&quot;, &quot;items&quot;: { &quot;type&quot;: { &quot;$ref&quot;: &quot;#/properties/column&quot; } } },</code><br><code>&quot;row&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Items related to whole row&quot;, &quot;properties&quot;: { &quot;index&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Absolute row index in dataset&quot; }, &quot;relativeIndex&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Relative row index. Index of currently rendered data&quot; }, &quot;cells&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Cell in row&quot;, &quot;items&quot;: { &quot;type&quot;: { &quot;$ref&quot;: &quot;#/properties/column&quot; } } } } } }, required: &#91;&quot;id&quot;&#93; }</code> |
|---|

The following example displays a lot of information about an Ad Hoc view in the console. You can use a generic script like this to examine your Ad Hoc views and determine which fields and data you can use to add interactive features.

| <code>visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function(v) { var ahv = v.adhocView({ resource: &quot;/public/Samples/Ad&#95;Hoc&#95;Views/01&#95;&#95;Geographic&#95;Results&#95;by&#95;Segment&quot;, container: &quot;#container&quot;, success: function() { console.log(&quot;All data available:&quot;); console.log(ahv.data()); console.log(&quot;Available filters:&quot;); console.log(determineFilters(ahv.data().metadata.inputParameters)); console.log(&quot;Expected fields in data on click:&quot;); console.log(determineFilters(ahv.data().metadata.outputParameters)); }, error: function(e) { console.log(e); }, linkOptions: { events: { click: function(ev, data, defaultHandler, extendedData) { console.log(&quot;Click&quot;); console.log(data, extendedData); } } } }); }); function determineFilters(parameters) { var res = &#91;&#93;; for (var i = 0; i &lt; parameters.length; i++) { res.push(parameters&#91;i&#93;.id); } return res; } HTML: &lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|
