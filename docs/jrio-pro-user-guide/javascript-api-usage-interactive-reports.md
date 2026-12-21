# JavaScript API Usage - Interactive Reports

Most reports rendered in the JasperReports Server native interface have interactive abilities such as column sorting provided by a feature called JIVE: Jaspersoft Interactive Viewer and Editor. The JIVE UI is the interface of the report viewer in JasperReports Server, and the same JIVE UI is replicated on reports generated in clients using Visualize.js.

Most reports rendered by the JasperReports IO service have interactive abilities such as column sorting provided by a feature called JIVE: Jaspersoft Interactive Viewer and Editor. The JIVE UI is the interface of the report viewer which can be implemented in client applications using the JasperReports IO JavaScript API.

Not only does the JIVE UI allow users to sort and filter regular reports, it also provides many opportunities for you to further customize the appearance and behavior of your reports through Visualize.js the JasperReports IO JavaScript API.

This chapter contains the following sections:

- Interacting With JIVE UI Components
- Using Floating Headers
- Changing the Chart Type
- Changing the Chart Properties
- Undo and Redo Actions
- Sorting Table Columns
- Filtering Table Columns
- Formatting Table Columns
- Conditional Formatting on Table Columns
- Sorting Crosstab Columns
- Sorting Crosstab Rows
- Implementing Search in Reports
- Providing Bookmarks in Reports
- Disabling the JIVE UI

## Interacting With JIVE UI Components

The `visualize.report` JasperReports IO report interface exposes the `updateComponent` function that gives your script access to the JIVE UI. Using the `updateComponent` function, you can programmatically interact with the JIVE UI to do such things as set the sort order on a specified column, add a filter, and change the chart type. In addition, the `undoAll` function acts as a reset.

For the API reference of the `visualize.report` JasperReports IO report interface, see [Report Functions](javascript-api-reference-report.md).

First, your script must enable the default JIVE UI to make its components available after running a report:

| <code>var report = v.report({ resource: &quot;/public/SampleReport&quot;, defaultJiveUi : { enabled: true } }); ... var components = report.data().components;</code> |
|---|

First, your script must enable the default JIVE UI to make its components available after running a report:

| <code>var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, defaultJiveUi : { enabled: true } }); ... var components = report.data().components;</code> |
|---|

The components that can be modified are columns and charts. These components of the JIVE UI have an ID, but it may change from execution to execution. To refer to these components, create your report in JRXML and use the `net.sf.jasperreports.components.name` property to name them. In the case of a column, this property should be set on the column definition in the table model. In Jaspersoft Studio, you can select the column in the Outline View, then go to **Properties &gt; Advanced**, and under **Misc &gt; Properties** you can define custom properties.

Then you can reference the component by this name, for example a column named `sales`, and use the `updateComponent` function to modify it.

| <code>report.updateComponent(&quot;sales&quot;, { sort : { order : &quot;asc&quot; } });</code> |
|---|

Or:

| <code>report.updateComponent({ name: &quot;sales&quot;, sort : { order : &quot;asc&quot; } });</code> |
|---|

We can also get an object that represents the named component of the JIVE UI:

| <code>var salesColumn = report .data() .components .filter(function(c){ return c.name === &quot;sales&quot;}) .pop();</code> |
|---|

The following example shows how to create buttons whose click events modify the report through the JIVE UI. This example assumes you have a report whose components already have names, in this case, columns named `my_accounts` and `my_dept`, and a chart named `revenue`:

| <code>visualize({ auth: { ... } }, function (v) {</code> |
|---|
| <code>//render report from provided resource var report = v.report({ resource: &quot;/public/SampleReport&quot;, container: &quot;#container&quot;, success: printComponentsNames, error: handleError }); $(&quot;#resetAll&quot;).on(&quot;click&quot;, function(){ report.undoAll(); }); $(&quot;#changeAccounts&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;my&#95;accounts&quot;, { sort: { order: &quot;asc&quot; }, filter: { operator: &quot;greater&#95;or&#95;equal&quot;, value: 15000 } }).fail(handleError); }); $(&quot;#changeDept&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;my&#95;dept&quot;, { sort: { order: &quot;desc&quot; } }).fail(handleError); }); $(&quot;#changeChart&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;revenue&quot;, { chartType: &quot;Pie&quot; }).fail(handleError); }); //show error function handleError(err){ alert(err.message); } function printComponentsNames(data){ data.components.forEach(function(c){ console.log(&quot;Component Name: &quot; + c.name, &quot;Component Label: &quot;+ c.label); }); } });</code> |

This example assumes you have a report whose components already have names, in this case, columns named `ORDERID` and `SHIPNAME`:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { //render report from provided resource var report = jrioClient.report({ resource: &quot;/samples/reports/OrdersTable&quot;, container: &quot;#reportContainer&quot;, success: printComponentsNames, error: handleError }); $(&quot;#resetAll&quot;).on(&quot;click&quot;, function() { report.undoAll(); }); $(&quot;#changeOrders&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERID&quot;, { sort: { order: &quot;asc&quot; }, filter: { operator: &quot;greater&#95;or&#95;equal&quot;, value: 10900 } }).fail(handleError); }); $(&quot;#sortCustomers&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;SHIPNAME&quot;, { sort: { order: &quot;desc&quot; } }).fail(handleError); }); //show error function handleError(err) { alert(err.message); } function printComponentsNames(data) { data.components.forEach(function(c) { console.log(&quot;Component Name: &quot; + c.name, &quot;Component Label: &quot; + c.label); }); } });</code> |
|---|

The associated HTML has buttons that will invoke the JavaScript actions on the JIVE UI:

| <code>&lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;resetAll&quot;&gt;Reset All&lt;/button&gt; &lt;button id=&quot;changeAccounts&quot;&gt;View Top Accounts&lt;/button&gt; &lt;button id=&quot;changeDept&quot;&gt;Sort Departments&lt;/button&gt; &lt;button id=&quot;changeChart&quot;&gt;Show Pie Chart&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The associated HTML has buttons that will invoke the JavaScript actions on the JIVE UI:

| <code>&lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;resetAll&quot;&gt;Reset All&lt;/button&gt; &lt;button id=&quot;changeOrders&quot;&gt;View Top Orders&lt;/button&gt; &lt;button id=&quot;sortCustomers&quot;&gt;Sort Customers&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Using Floating Headers

One feature of the JIVE UI for tables and crosstabs is the floating header. When you turn on floating headers, the header rows of a table or crosstab float at the top of the container when you scroll down. The report container must allow scrolling for this to take effect. This means that CSS property `overflow` with values like `scroll` or `auto` must be specifically set for the report container.

To turn on floating headers for your interactive reports, set the following parameters when you enable the JIVE UI:

| <code>var report = v.report({ resource: &quot;/public/SampleReport&quot;, defaultJiveUi : { floatingTableHeadersEnabled: true, floatingCrosstabHeadersEnabled: true } });</code> |
|---|

To turn on floating headers for your interactive reports, set the following parameters when you enable the JIVE UI:

| <code>var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, defaultJiveUi : { floatingTableHeadersEnabled: true, floatingCrosstabHeadersEnabled: true } });</code> |
|---|

## Changing the Chart Type

If you have the name of a chart component, you can easily set a new chart type and redraw the chart.

| <code>var mySalesChart = report .data() .components .filter(function(c){ return c.name === &quot;salesChart&quot;}) .pop(); mySalesChart.chartType = &quot;Bar&quot;; report .updateComponent(mySalesChart) .done(function(){ alert(&quot;Chart type changed!&quot;); }) .fail(function(err){ alert(err.message); });</code> |
|---|

Or:

| <code>report .updateComponent(&quot;salesChart&quot;, { chartType: &quot;Bar&quot; }) .done(function(){ alert(&quot;Chart type changed!&quot;); }) .fail(function(err){ alert(err.message); });</code> |
|---|

The following example creates a drop-down menu that lets users change the chart type. You could also set the chart type according to other states in your client.

This code also relies on the `report.chart.types` interface described in [Discovering Available Charts and Formats](javascript-api-reference-report.md).

| <code>visualize({ auth: { ... } }, function (v) { //persisted chart name var chartName = &quot;geo&#95;by&#95;seg&quot;, $select = buildControl(&quot;Chart types: &quot;, v.report.chart.types), report = v.report({ resource: &quot;/public/Reports/1.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;, container: &quot;#container&quot;, success: selectDefaultChartType }); $select.on(&quot;change&quot;, function () { report.updateComponent(chartName, { chartType: $(this).val() }) .done(function (component) { chartComponent = component; }) .fail(function (error) { alert(error); }); }); function selectDefaultChartType(data) { var component = data.components .filter(function (c) { return c.name === chartName; }) .pop(); if (component) { $select.find(&quot;option&#91;value=&#x27;&quot; + component.chartType + &quot;&#x27;&#93;&quot;) .attr(&quot;selected&quot;, &quot;selected&quot;); } }</code> |
|---|
| <code>function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } console.log(options); if (!options.length) { console.log(options); } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); var $control = $(content); $control.insertBefore($(&quot;#container&quot;)); return $control; } });</code> |

This code also relies on the `report.chart.types` interface.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { //persisted chart name var chartName = &quot;chartOne&quot;, $select = buildControl(&quot;Chart types: &quot;, jrioClient.report.chart.types), report = jrioClient.report({ resource: &quot;/samples/reports/highcharts/HighchartsChart&quot;, container: &quot;#reportContainer&quot;, success: selectDefaultChartType }); $select.on(&quot;change&quot;, function () { report.updateComponent(chartName, { chartType: $(this).val() }) .done(function (component) { chartComponent = component; }) .fail(function (error) { alert(error); }); }); function selectDefaultChartType(data) { var component = data.components .filter(function (c) { return c.name === chartName; }) .pop(); if (component) { $select.find(&quot;option&#91;value=&#x27;&quot; + component.chartType + &quot;&#x27;&#93;&quot;) .attr(&quot;selected&quot;, &quot;selected&quot;); } } function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } console.log(options); if (!options.length) { console.log(options); } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); var $control = $(content); $control.insertBefore($(&quot;#reportContainer&quot;)); return $control; } });</code> |
|---|

As shown in the following HTML, the control for the chart type is created dynamically by the JavaScript:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

As shown in the following HTML, the control for the chart type is created dynamically by the JavaScript:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;!--Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Changing the Chart Properties

Those chart components that are based on Highcharts have a lot of interactivity such as built-in zooming and animation. The built-in zooming lets users select data, for example columns in a chart, but it can also interfere with touch interfaces. With Visualize.js the JasperReports IO JavaScript API, you have full control over these features and you can choose to allow your users access to them or not. For example, animation can be slow on mobile devices, so you could turn off both zooming and animation. Alternatively, if your users have a range of mobile devices, tablets, and desktop computers, then you could give users the choice of turning on or off these properties themselves.

The following example creates buttons to toggle several chart properties and demonstrates how to control them programmatically. First the HTML to create the buttons:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;disableAnimation&quot;&gt;disable animation&lt;/button&gt; &lt;button id=&quot;enableAnimation&quot;&gt;enable animation&lt;/button&gt; &lt;button id=&quot;resetAnimation&quot;&gt;reset animation to initial state&lt;/button&gt; &lt;button id=&quot;disableZoom&quot;&gt;disable zoom&lt;/button&gt; &lt;button id=&quot;zoomX&quot;&gt;set zoom to &#x27;x&#x27; type&lt;/button&gt; &lt;button id=&quot;zoomY&quot;&gt;set zoom to &#x27;y&#x27; type&lt;/button&gt; &lt;button id=&quot;zoomXY&quot;&gt;set zoom to &#x27;xy&#x27; type&lt;/button&gt; &lt;button id=&quot;resetZoom&quot;&gt;reset zoom to initial state&lt;/button&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The following example creates buttons to toggle several chart properties and demonstrates how to control them programmatically. First the HTML to create the buttons:

| <code>&lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;disableAnimation&quot;&gt;disable animation&lt;/button&gt; &lt;button id=&quot;enableAnimation&quot;&gt;enable animation&lt;/button&gt; &lt;button id=&quot;resetAnimation&quot;&gt;reset animation to initial state&lt;/button&gt; &lt;button id=&quot;disableZoom&quot;&gt;disable zoom&lt;/button&gt; &lt;button id=&quot;zoomX&quot;&gt;set zoom to &#x27;x&#x27; type&lt;/button&gt; &lt;button id=&quot;zoomY&quot;&gt;set zoom to &#x27;y&#x27; type&lt;/button&gt; &lt;button id=&quot;zoomXY&quot;&gt;set zoom to &#x27;xy&#x27; type&lt;/button&gt; &lt;button id=&quot;resetZoom&quot;&gt;reset zoom to initial state&lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

Here are the API calls to set the various chart properties:

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { var report = v.report({ resource: &quot;/public/Samples/Reports/01.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;, container: &quot;#container&quot;, error: function(e) { alert(e); } });</code> |
|---|
| <code>function changeChartProperty(prop, value) { var chartProps = report.chart(); if (typeof value === &quot;undefined&quot;) { delete chartProps&#91;prop&#93;; } else { chartProps&#91;prop&#93; = value; } report.chart(chartProps).run().fail(function(e) { alert(e); }); } $(&quot;#disableAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;, false); });</code> |
| <code>$(&quot;#enableAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;, true); }); $(&quot;#resetAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;); }); $(&quot;#disableZoom&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, false); }); $(&quot;#zoomX&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;x&quot;); }); $(&quot;#zoomY&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;y&quot;); }); $(&quot;#zoomXY&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;xy&quot;); }); $(&quot;#resetZoom&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;); }); });</code> |

Here are the API calls to set the various chart properties:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ resource: &quot;/samples/reports/highcharts/HighchartsChart&quot;, container: &quot;#reportContainer&quot;, error: function(e) { alert(e); } }); function changeChartProperty(prop, value) { var chartProps = report.chart(); if (typeof value === &quot;undefined&quot;) { delete chartProps&#91;prop&#93;; } else { chartProps&#91;prop&#93; = value; } report.chart(chartProps).run().fail(function(e) { alert(e); }); } $(&quot;#disableAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;, false); }); $(&quot;#enableAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;, true); }); $(&quot;#resetAnimation&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;animation&quot;); }); $(&quot;#disableZoom&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, false); }); $(&quot;#zoomX&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;x&quot;); }); $(&quot;#zoomY&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;y&quot;); }); $(&quot;#zoomXY&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;, &quot;xy&quot;); }); $(&quot;#resetZoom&quot;).on(&quot;click&quot;, function() { changeChartProperty(&quot;zoom&quot;); }); });</code> |
|---|

## Undo and Redo Actions

As in JasperReports Server, the JIVE UI supports undo and redo actions that you can access programmatically with Visualize.js. As in many applications, undo and redo actions act like a stack, and the `canUndo` and `canRedo` events notify your page you are at either end of the stack.

| <code>visualize({ auth: { ... } }, function (v) { var chartComponent, report = v.report({ resource: &quot;/public/Samples/Reports/1.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;, container: &quot;#container&quot;, events: { canUndo: function (canUndo) { if (canUndo) { $(&quot;#undo, #undoAll&quot;).removeAttr(&quot;disabled&quot;); } else { $(&quot;#undo, #undoAll&quot;).attr(&quot;disabled&quot;, &quot;disabled&quot;); } }, canRedo: function (canRedo) { if (canRedo) { $(&quot;#redo&quot;).removeAttr(&quot;disabled&quot;); } else { $(&quot;#redo&quot;).attr(&quot;disabled&quot;, &quot;disabled&quot;); } }</code> |
|---|
| <code>}, success: function (data) { chartComponent = data.components.pop(); $(&quot;option&#91;value=&#x27;&quot; + chartComponent.chartType + &quot;&#x27;&#93;&quot;).attr(&quot;selected&quot;, &quot;selected&quot;); } }); var chartTypeSelect = buildChartTypeSelect(report); chartTypeSelect.on(&quot;change&quot;, function () { report.updateComponent(chartComponent.id, { chartType: $(this).val() }) .done(function (component) { chartComponent = component; }) .fail(function (error) { console.log(error); alert(error); }); }); $(&quot;#undo&quot;).on(&quot;click&quot;, function () { report.undo().fail(function (err) { alert(err); }); }); $(&quot;#redo&quot;).on(&quot;click&quot;, function () { report.redo().fail(function (err) { alert(err); }); }); $(&quot;#undoAll&quot;).on(&quot;click&quot;, function () { report.undoAll().fail(function (err) { alert(err); }); }); });</code> |
| <code>function buildChartTypeSelect(report) { var chartTypes = report.schema(&quot;chart&quot;).properties.chartType.enum, chartTypeSelect = $(&quot;#chartType&quot;); $.each(chartTypes, function (index, type) { chartTypeSelect.append(&quot;&quot; + type + &quot;&quot;); }); return chartTypeSelect; }</code> |

The JIVE UI supports undo and redo actions that you can access programmatically with the JasperReports IO JavaScript API. As in many applications, undo and redo actions act like a stack, and the `canUndo` and `canRedo` events notify your page you are at either end of the stack.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var chartComponent, report = jrioClient.report({ resource: &quot;/samples/reports/highcharts/HighchartsChart&quot;, container: &quot;#reportContainer&quot;, events: { canUndo: function(canUndo) { if (canUndo) { $(&quot;#undo, #undoAll&quot;).removeAttr(&quot;disabled&quot;); } else { $(&quot;#undo, #undoAll&quot;).attr(&quot;disabled&quot;, &quot;disabled&quot;); } }, canRedo: function(canRedo) { if (canRedo) { $(&quot;#redo&quot;).removeAttr(&quot;disabled&quot;); } else { $(&quot;#redo&quot;).attr(&quot;disabled&quot;, &quot;disabled&quot;); } } }, success: function(data) { chartComponent = data.components.pop(); $(&quot;option&#91;value=&#x27;&quot; + chartComponent.chartType + &quot;&#x27;&#93;&quot;).attr(&quot;selected&quot;, &quot;selected&quot;); } }); var chartTypeSelect = buildChartTypeSelect(jrioClient.report); chartTypeSelect.on(&quot;change&quot;, function() { report.updateComponent(chartComponent.id, { chartType: $(this).val() }) .done(function(component) { chartComponent = component; console.log(&quot;ttttt:&quot; + $(this).val()); }) .fail(function(error) { console.log(error); alert(error); }); }); $(&quot;#undo&quot;).on(&quot;click&quot;, function() { report.undo().fail(function(err) { alert(err); }); }); $(&quot;#redo&quot;).on(&quot;click&quot;, function() { report.redo().fail(function(err) { alert(err); }); }); $(&quot;#undoAll&quot;).on(&quot;click&quot;, function () { report.undoAll().fail(function (err) { alert(err); }); }); }); function buildChartTypeSelect(report) { chartTypeSelect = $(&quot;#chartType&quot;); var chartTypes = report.chart.types; chartTypeSelect = $(&quot;#chartType&quot;); $.each(chartTypes, function (index, type) { chartTypeSelect.append(&quot;&lt;option value=&#92;&quot;&quot; + type + &quot;&#92;&quot;&gt;&quot; + type + &quot;&lt;/option&gt;&quot;); }); return chartTypeSelect; }</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;chartType&quot;&gt;&lt;/select&gt; &lt;button id=&quot;undo&quot; disabled=&quot;disabled&quot;&gt;Undo&lt;/button&gt; &lt;button id=&quot;redo&quot; disabled=&quot;disabled&quot;&gt;Redo&lt;/button&gt; &lt;button id=&quot;undoAll&quot; disabled=&quot;disabled&quot;&gt;Undo All&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;chartType&quot;&gt;&lt;/select&gt; &lt;button id=&quot;undo&quot; disabled=&quot;disabled&quot;&gt;Undo&lt;/button&gt; &lt;button id=&quot;redo&quot; disabled=&quot;disabled&quot;&gt;Redo&lt;/button&gt; &lt;button id=&quot;undoAll&quot; disabled=&quot;disabled&quot;&gt;Undo All&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Sorting Table Columns

This code example shows how to set the three possible sorting orders on a column in the JIVE UI: ascending, descending, and no sorting.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ resource: &quot;/public/Samples/Reports/5g.AccountsReport&quot;, container: &quot;#container&quot;, error: showError }); $(&quot;#sortAsc&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: { order: &quot;asc&quot; } }) .fail(showError); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: { order: &quot;desc&quot; } }) .fail(showError); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: {} }).fail(showError); }); function showError(err) { alert(err); } });</code> |
|---|

This code example shows how to set the three possible sorting orders on a column in the JIVE UI: ascending, descending, and no sorting.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ resource:&quot;/samples/reports/TableReport&quot;, container: &quot;#reportContainer&quot;, error: showError }); $(&quot;#sortAsc&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: { order: &quot;asc&quot; } }) .fail(showError); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: { order: &quot;desc&quot; } }) .fail(showError); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function () { report.updateComponent(&quot;name&quot;, { sort: {} }).fail(showError); }); function showError(err) { alert(err); } });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort NAME column ASCENDING&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort NAME column DESCENDING&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Reset NAME column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort NAME column ASCENDING&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort NAME column DESCENDING&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Reset NAME column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Filtering Table Columns

This code example shows how to define filters on columns of various data types (dates, strings, numeric) in the JIVE UI. It also shows several filter operator such as `equal`, `greater`, `between`, `contain` (for string matching), and `before (for times and dates)`.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ resource:&quot;/public/viz/report&#95;with&#95;different&#95;column&#95;types&quot;, container: &quot;#container&quot;, error: function(err) { alert(err); } }); $(&quot;#setTimestampRange&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;timestamp&quot;, { filter: { operator: &quot;between&quot;, value: &#91;$(&quot;#betweenDates1&quot;).val(), $(&quot;#betweenDates2&quot;).val()&#93; } }).fail(handleError); });</code> |
|---|
| <code>$(&quot;#resetTimestampFilter&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;timestamp&quot;, { filter: {} }).fail(handleError); });</code> |
| <code>$(&quot;#setBooleanTrue&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;boolean&quot;, { filter: { operator: &quot;equal&quot;, value: true } }).fail(handleError); }); $(&quot;#resetBoolean&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;boolean&quot;, { filter: {} }).fail(handleError); }); $(&quot;#setStringContains&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;string&quot;, { filter: { operator: &quot;contain&quot;, value: $(&quot;#stringContains&quot;).val() } }).fail(handleError); }); $(&quot;#resetString&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;string&quot;, { filter: {} }).fail(handleError); }); $(&quot;#setNumericGreater&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;double&quot;, { filter: { operator: &quot;greater&quot;, value: parseFloat($(&quot;#numericGreater&quot;).val(), 10) } }).fail(handleError); }); $(&quot;#resetNumeric&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;double&quot;, { filter: {} }).fail(handleError); }); $(&quot;#setTimeBefore&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;time&quot;, { filter: { operator: &quot;before&quot;, value: $(&quot;#timeBefore&quot;).val() } }).fail(handleError); }); $(&quot;#resetTime&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;column&#95;time&quot;, { filter: {} }).fail(handleError); }); }); function handleError(err) { console.log(err); alert(err); }</code> |

This code example shows how to define filters on columns of various data types (dates, strings, numeric) in the JIVE UI. It also shows several filter operator such as `equal`, `greater`, `between`, `contain` (for string matching), and `before (for times and dates)`.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ resource:&quot;/samples/reports/OrdersTable&quot;, container: &quot;#reportContainer&quot;, error: function(err) { alert(err); } }); $(&quot;#setTimestampRange&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERDATE&quot;, { filter: { operator: &quot;between&quot;, value: &#91;$(&quot;#betweenDates1&quot;).val(), $(&quot;#betweenDates2&quot;).val()&#93; } }).fail(handleError); }); $(&quot;#resetTimestampFilter&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERDATE&quot;, { filter: {} }).fail(handleError); }); $(&quot;#setStringContains&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;SHIPNAME&quot;, { filter: { operator: &quot;contain&quot;, value: $(&quot;#stringContains&quot;).val() } }).fail(handleError); }); $(&quot;#resetString&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;SHIPNAME&quot;, { filter: {} }).fail(handleError); }); $(&quot;#setNumericGreater&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERID&quot;, { filter: { operator: &quot;greater&quot;, value: parseFloat($(&quot;#numericGreater&quot;).val(), 10) } }).fail(handleError); }); $(&quot;#resetNumeric&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERID&quot;, { filter: {} }).fail(handleError); }); }); function handleError(err) { console.log(err); alert(err); }</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;input type=&quot;text&quot; value=&quot;2014-04-10T00:00:00&quot; id=&quot;betweenDates1&quot;/&gt; - &lt;input type=&quot;text&quot; id=&quot;betweenDates2&quot; value=&quot;2014-04-24T00:00:00&quot;/&gt; &lt;button id=&quot;setTimestampRange&quot;&gt;Set timestamp range&lt;/button&gt; &lt;button id=&quot;resetTimestampFilter&quot;&gt;Reset timestamp filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;button id=&quot;setBooleanTrue&quot;&gt;Filter boolean column to true&lt;/button&gt; &lt;button id=&quot;resetBoolean&quot;&gt;Reset boolean filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;input type=&quot;text&quot; value=&quot;hou&quot; id=&quot;stringContains&quot;/&gt; &lt;button id=&quot;setStringContains&quot;&gt;Set string column contains&lt;/button&gt; &lt;button id=&quot;resetString&quot;&gt;Reset string filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;input type=&quot;text&quot; value=&quot;40.99&quot; id=&quot;numericGreater&quot;/&gt; &lt;button id=&quot;setNumericGreater&quot;&gt;Set numeric column greater than&lt;/button&gt; &lt;button id=&quot;resetNumeric&quot;&gt;Reset numeric filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;input type=&quot;text&quot; value=&quot;13:15:43&quot; id=&quot;timeBefore&quot;/&gt; &lt;button id=&quot;setTimeBefore&quot;&gt;Set time column before than&lt;/button&gt; &lt;button id=&quot;resetTime&quot;&gt;Reset time filter&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;input type=&quot;text&quot; value=&quot;1997-01-10T00:00:00&quot; id=&quot;betweenDates1&quot;/&gt; - &lt;input type=&quot;text&quot; id=&quot;betweenDates2&quot; value=&quot;1997-10-24T00:00:00&quot;/&gt; &lt;button id=&quot;setTimestampRange&quot;&gt;Set timestamp range&lt;/button&gt; &lt;button id=&quot;resetTimestampFilter&quot;&gt;Reset timestamp filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;input type=&quot;text&quot; value=&quot;ctu&quot; id=&quot;stringContains&quot;/&gt; &lt;button id=&quot;setStringContains&quot;&gt;Set string column contains&lt;/button&gt; &lt;button id=&quot;resetString&quot;&gt;Reset string filter&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;input type=&quot;text&quot; value=&quot;10500&quot; id=&quot;numericGreater&quot;/&gt; &lt;button id=&quot;setNumericGreater&quot;&gt;Set numeric column greater than&lt;/button&gt; &lt;button id=&quot;resetNumeric&quot;&gt;Reset numeric filter&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Formatting Table Columns

The JIVE UI allows you to format columns by setting the alignment, color, font, size, and background of text in both headings and cells. You can also set the numeric format of cells, such as the precision, negative indicator, and currency. Note that the initial appearance of any numbers also depends on the locale set either by default on JasperReports Server, or specified in your script request, as described in [Requesting the Visualize.js Script](api-reference-visualize-js.md).

| <code>visualize({ auth: { ... } }, function (v) { var columns, report = v.report({ resource: &quot;/public/viz/report&#95;with&#95;different&#95;column&#95;types&quot;, container: &quot;#container&quot;, events: {</code> |
|---|
| <code>reportCompleted: function (status, error) { if (status === &quot;ready&quot;) { columns = &#95;.filter(report.data().components, function (component) { return component.componentType == &quot;tableColumn&quot;; }); var column4 = columns&#91;4&#93;; $(&quot;#label&quot;).val(column4.label); $(&quot;#headingFormatAlign&quot;).val(column4.headingFormat.align); $(&quot;#headingFormatBgColor&quot;).val(column4.headingFormat.backgroundColor); $(&quot;#headingFormatFontSize&quot;).val(column4.headingFormat.font.size); $(&quot;#headingFormatFontColor&quot;).val(column4.headingFormat.font.color); $(&quot;#headingFormatFontName&quot;).val(column4.headingFormat.font.name); if (column4.headingFormat.font.bold) { $(&quot;#headingFormatFontBold&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontBold&quot;).removeAttr(&quot;checked&quot;); } if (column4.headingFormat.font.italic) { $(&quot;#headingFormatFontItalic&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontItalic&quot;).removeAttr(&quot;checked&quot;); } if (column4.headingFormat.font.underline) { $(&quot;#headingFormatFontUnderline&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontUnderline&quot;).removeAttr(&quot;checked&quot;); } $(&quot;#detailsRowFormatAlign&quot;).val(column4.detailsRowFormat.align); $(&quot;#detailsRowFormatBgColor&quot;).val(column4.detailsRowFormat.backgroundColor); $(&quot;#detailsRowFormatFontSize&quot;).val(column4.detailsRowFormat.font.size); $(&quot;#detailsRowFormatFontColor&quot;).val(column4.detailsRowFormat.font.color); $(&quot;#detailsRowFormatFontName&quot;).val(column4.detailsRowFormat.font.name); if (column4.detailsRowFormat.font.bold) { $(&quot;#detailsRowFormatFontBold&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontBold&quot;).removeAttr(&quot;checked&quot;); } if (column4.detailsRowFormat.font.italic) { $(&quot;#detailsRowFormatFontItalic&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontItalic&quot;).removeAttr(&quot;checked&quot;); } if (column4.detailsRowFormat.font.underline) { $(&quot;#detailsRowFormatFontUnderline&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontUnderline&quot;).removeAttr(&quot;checked&quot;); } $(&quot;#detailsRowFormatPatternNegativeFormat&quot;).val( column4.detailsRowFormat.pattern.negativeFormat); $(&quot;#detailsRowFormatPatternPrecision&quot;).val( column4.detailsRowFormat.pattern.precision); $(&quot;#detailsRowFormatPatternCurrency&quot;).val( column4.detailsRowFormat.pattern.currency &#124;&#124; &quot;&quot;); if (column4.detailsRowFormat.pattern.percentage) { $(&quot;#detailsRowFormatPatternPercentage&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatPatternPercentage&quot;).removeAttr(&quot;checked&quot;); } if (column4.detailsRowFormat.pattern.grouping) { $(&quot;#detailsRowFormatPatternGrouping&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatPatternGrouping&quot;).removeAttr(&quot;checked&quot;); } } } }, error: function (err) { alert(err); } }); $(&quot;#changeHeadingFormat&quot;).on(&quot;click&quot;, function () { report.updateComponent(columns&#91;4&#93;.id, { headingFormat: { align: $(&quot;#headingFormatAlign&quot;).val(), backgroundColor: $(&quot;#headingFormatBgColor&quot;).val(), font: { size: parseFloat($(&quot;#headingFormatFontSize&quot;).val()), color: $(&quot;#headingFormatFontColor&quot;).val(), underline: $(&quot;#headingFormatFontUnderline&quot;).is(&quot;:checked&quot;), bold: $(&quot;#headingFormatFontBold&quot;).is(&quot;:checked&quot;), italic: $(&quot;#headingFormatFontItalic&quot;).is(&quot;:checked&quot;), name: $(&quot;#headingFormatFontName&quot;).val() } } }).fail(function (e) { alert(e); }); }); $(&quot;#changeDetailsRowFormat&quot;).on(&quot;click&quot;, function () { report.updateComponent(columns&#91;4&#93;.id, { detailsRowFormat: { align: $(&quot;#detailsRowFormatAlign&quot;).val(), backgroundColor: $(&quot;#detailsRowFormatBgColor&quot;).val(), font: { size: parseFloat($(&quot;#detailsRowFormatFontSize&quot;).val()), color: $(&quot;#detailsRowFormatFontColor&quot;).val(), underline: $(&quot;#detailsRowFormatFontUnderline&quot;).is(&quot;:checked&quot;), bold: $(&quot;#detailsRowFormatFontBold&quot;).is(&quot;:checked&quot;), italic: $(&quot;#detailsRowFormatFontItalic&quot;).is(&quot;:checked&quot;), name: $(&quot;#detailsRowFormatFontName&quot;).val() }, pattern: { negativeFormat: $(&quot;#detailsRowFormatPatternNegativeFormat&quot;).val(), currency: $(&quot;#detailsRowFormatPatternCurrency&quot;).val() &#124;&#124; null, precision: parseInt($(&quot;#detailsRowFormatPatternPrecision&quot;).val(), 10), percentage: $(&quot;#detailsRowFormatPatternPercentage&quot;).is(&quot;:checked&quot;), grouping: $(&quot;#detailsRowFormatPatternGrouping&quot;).is(&quot;:checked&quot;) } } }).fail(function (e) { alert(e); }); }); $(&quot;#changeLabel&quot;).on(&quot;click&quot;, function () { report.updateComponent(columns&#91;4&#93;.id, {</code><br><code>label: $(&quot;#label&quot;).val() }).fail(function (e) { alert(e); }); }); });</code> |

The JIVE UI allows you to format columns by setting the alignment, color, font, size, and background of text in both headings and cells. You can also set the numeric format of cells, such as the precision, negative indicator, and currency.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var columns, report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, container: &quot;#reportContainer&quot;, events: { reportCompleted: function(status, error) { if (status === &quot;ready&quot;) { columns = &#95;.filter(report.data().components, function(component) { return component.componentType == &quot;tableColumn&quot;; }); var column4 = columns&#91;4&#93;; $(&quot;#label&quot;).val(column4.label); $(&quot;#headingFormatAlign&quot;).val(column4.headingFormat.align); $(&quot;#headingFormatBgColor&quot;).val(column4.headingFormat.backgroundColor); $(&quot;#headingFormatFontSize&quot;).val(column4.headingFormat.font.size); $(&quot;#headingFormatFontColor&quot;).val(column4.headingFormat.font.color); $(&quot;#headingFormatFontName&quot;).val(column4.headingFormat.font.name);</code> |
|---|
| <code>if (column4.headingFormat.font.bold) { $(&quot;#headingFormatFontBold&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontBold&quot;).removeAttr(&quot;checked&quot;); } if (column4.headingFormat.font.italic) { $(&quot;#headingFormatFontItalic&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontItalic&quot;).removeAttr(&quot;checked&quot;); } if (column4.headingFormat.font.underline) { $(&quot;#headingFormatFontUnderline&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#headingFormatFontUnderline&quot;).removeAttr(&quot;checked&quot;); } $(&quot;#detailsRowFormatAlign&quot;).val(column4.detailsRowFormat.align); $(&quot;#detailsRowFormatBgColor&quot;).val(column4.detailsRowFormat.backgroundColor); $(&quot;#detailsRowFormatFontSize&quot;).val(column4.detailsRowFormat.font.size); $(&quot;#detailsRowFormatFontColor&quot;).val(column4.detailsRowFormat.font.color); $(&quot;#detailsRowFormatFontName&quot;).val(column4.detailsRowFormat.font.name); if (column4.detailsRowFormat.font.bold) { $(&quot;#detailsRowFormatFontBold&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontBold&quot;).removeAttr(&quot;checked&quot;); } if (column4.detailsRowFormat.font.italic) { $(&quot;#detailsRowFormatFontItalic&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontItalic&quot;).removeAttr(&quot;checked&quot;); } if (column4.detailsRowFormat.font.underline) { $(&quot;#detailsRowFormatFontUnderline&quot;).attr(&quot;checked&quot;, &quot;checked&quot;); } else { $(&quot;#detailsRowFormatFontUnderline&quot;).removeAttr(&quot;checked&quot;); } } } }, error: function(err) { alert(err); } }); $(&quot;#changeHeadingFormat&quot;).on(&quot;click&quot;, function() { report.updateComponent(columns&#91;4&#93;.id, { headingFormat: { align: $(&quot;#headingFormatAlign&quot;).val(), backgroundColor: $(&quot;#headingFormatBgColor&quot;).val(), font: { size: parseFloat($(&quot;#headingFormatFontSize&quot;).val()), color: $(&quot;#headingFormatFontColor&quot;).val(), underline: $(&quot;#headingFormatFontUnderline&quot;).is(&quot;:checked&quot;), bold: $(&quot;#headingFormatFontBold&quot;).is(&quot;:checked&quot;), italic: $(&quot;#headingFormatFontItalic&quot;).is(&quot;:checked&quot;), name: $(&quot;#headingFormatFontName&quot;).val() } }</code> |
| <code>}).fail(function(e) { alert(e); }); }); $(&quot;#changeDetailsRowFormat&quot;).on(&quot;click&quot;, function() { report.updateComponent(columns&#91;4&#93;.id, { detailsRowFormat: { align: $(&quot;#detailsRowFormatAlign&quot;).val(), backgroundColor: $(&quot;#detailsRowFormatBgColor&quot;).val(), font: { size: parseFloat($(&quot;#detailsRowFormatFontSize&quot;).val()), color: $(&quot;#detailsRowFormatFontColor&quot;).val(), underline: $(&quot;#detailsRowFormatFontUnderline&quot;).is(&quot;:checked&quot;), bold: $(&quot;#detailsRowFormatFontBold&quot;).is(&quot;:checked&quot;), italic: $(&quot;#detailsRowFormatFontItalic&quot;).is(&quot;:checked&quot;), name: $(&quot;#detailsRowFormatFontName&quot;).val() } } }).fail(function(e) { alert(e); }); }); $(&quot;#changeLabel&quot;).on(&quot;click&quot;, function() { report.updateComponent(columns&#91;4&#93;.id, { label: $(&quot;#label&quot;).val() }).fail(function(e) { alert(e); }); }); });</code> |

The associated HTML has static controls for selecting all the formatting options that the script above can modify in the report.

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div style=&quot;float: left;&quot;&gt; &lt;h3&gt;Heading format for 5th column&lt;/h3&gt; Align: &lt;select id=&quot;headingFormatAlign&quot;&gt; &lt;option value=&quot;left&quot;&gt;left&lt;/option&gt; &lt;option value=&quot;center&quot;&gt;center&lt;/option&gt; &lt;option value=&quot;right&quot;&gt;right&lt;/option&gt;&lt;/select&gt; &lt;br/&gt; Background color: &lt;input type=&quot;text&quot; id=&quot;headingFormatBgColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font size: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontSize&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font color: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font name: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontName&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Bold: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontBold&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Italic: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontItalic&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Underline: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontUnderline&quot; value=&quot;true&quot;/&gt; &lt;br/&gt;&lt;br/&gt; &lt;button id=&quot;changeHeadingFormat&quot;&gt;Change heading format&lt;/button&gt; &lt;/div&gt; &lt;div style=&quot;float: left;&quot;&gt; &lt;h3&gt;Details row format for 5th column&lt;/h3&gt; Align: &lt;select id=&quot;detailsRowFormatAlign&quot;&gt; &lt;option value=&quot;left&quot;&gt;left&lt;/option&gt; &lt;option value=&quot;center&quot;&gt;center&lt;/option&gt; &lt;option value=&quot;right&quot;&gt;right&lt;/option&gt;&lt;/select&gt; &lt;br/&gt; Background color: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatBgColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font size: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontSize&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font color: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font name: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontName&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Bold: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontBold&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Italic: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontItalic&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Underline: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontUnderline&quot; value=&quot;true&quot;/&gt; &lt;br/&gt;&lt;br/&gt; &lt;b&gt;Number pattern:&lt;/b&gt; &lt;br/&gt; Negative format: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatPatternNegativeFormat&quot;/&gt; &lt;br/&gt; Precision: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatPatternPrecision&quot;/&gt; &lt;br/&gt; Currency: &lt;select id=&quot;detailsRowFormatPatternCurrency&quot;&gt; &lt;option value=&quot;&quot;&gt;----&lt;/option&gt; &lt;option value=&quot;USD&quot;&gt;USD&lt;/option&gt; &lt;option value=&quot;EUR&quot;&gt;EUR&lt;/option&gt; &lt;option value=&quot;GBP&quot;&gt;GBP&lt;/option&gt; &lt;option value=&quot;YEN&quot;&gt;YEN&lt;/option&gt; &lt;option value=&quot;LOCALE&#95;SPECIFIC&quot;&gt;LOCALE&#95;SPECIFIC&lt;/option&gt; &lt;/select&gt; &lt;br/&gt; Thousands grouping: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatPatternGrouping&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Percentage: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatPatternPercentage&quot; value=&quot;true&quot;/&gt; &lt;br/&gt;&lt;br/&gt; &lt;button id=&quot;changeDetailsRowFormat&quot;&gt;Change details row format&lt;/button&gt; &lt;/div&gt; &lt;div style=&quot;float: left;&quot;&gt; &lt;h3&gt;Change label of 5th column&lt;/h3&gt; &lt;br/&gt; Label &lt;input type=&quot;text&quot; id=&quot;label&quot;/&gt; &lt;br/&gt; &lt;button id=&quot;changeLabel&quot;&gt;Change label&lt;/button&gt; &lt;/div&gt; &lt;div style=&quot;clear: both;&quot;&gt;&lt;/div&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The associated HTML has static controls for selecting all the formatting options that the script above can modify in the report.

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;div &gt; &lt;h3&gt;Heading format for 5th column&lt;/h3&gt; Align: &lt;select id=&quot;headingFormatAlign&quot;&gt; &lt;option value=&quot;left&quot;&gt;left&lt;/option&gt; &lt;option value=&quot;center&quot;&gt;center&lt;/option&gt; &lt;option value=&quot;right&quot;&gt;right&lt;/option&gt;&lt;/select&gt; &lt;br/&gt; Background color: &lt;input type=&quot;text&quot; id=&quot;headingFormatBgColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font size: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontSize&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font color: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font name: &lt;input type=&quot;text&quot; id=&quot;headingFormatFontName&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Bold: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontBold&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Italic: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontItalic&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Underline: &lt;input type=&quot;checkbox&quot; id=&quot;headingFormatFontUnderline&quot; value=&quot;true&quot;/&gt; &lt;br/&gt;&lt;br/&gt; &lt;button id=&quot;changeHeadingFormat&quot;&gt;Change heading format&lt;/button&gt; &lt;/div&gt; &lt;div &gt; &lt;h3&gt;Details row format for 5th column&lt;/h3&gt; Align: &lt;select id=&quot;detailsRowFormatAlign&quot;&gt; &lt;option value=&quot;left&quot;&gt;left&lt;/option&gt; &lt;option value=&quot;center&quot;&gt;center&lt;/option&gt; &lt;option value=&quot;right&quot;&gt;right&lt;/option&gt;&lt;/select&gt; &lt;br/&gt; Background color: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatBgColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font size: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontSize&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font color: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontColor&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Font name: &lt;input type=&quot;text&quot; id=&quot;detailsRowFormatFontName&quot; value=&quot;&quot;/&gt; &lt;br/&gt; Bold: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontBold&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Italic: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontItalic&quot; value=&quot;true&quot;/&gt; &lt;br/&gt; Underline: &lt;input type=&quot;checkbox&quot; id=&quot;detailsRowFormatFontUnderline&quot; value=&quot;true&quot;/&gt; &lt;br/&gt;&lt;br/&gt; &lt;button id=&quot;changeDetailsRowFormat&quot;&gt;Change details row format&lt;/button&gt; &lt;/div&gt; &lt;div &gt; &lt;h3&gt;Change label of 5th column&lt;/h3&gt; &lt;br/&gt; Label &lt;input type=&quot;text&quot; id=&quot;label&quot;/&gt; &lt;br/&gt; &lt;button id=&quot;changeLabel&quot;&gt;Change label&lt;/button&gt; &lt;/div&gt; &lt;div &gt;&lt;/div&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Conditional Formatting on Table Columns

The JIVE UI also supports conditional formatting so that you can change the appearance of a cell's contents based on its value. This example highlights cells in a given column that have a certain value by changing their text color and the cell background color. Note that the column name must be known ahead of time, for example by looking at your JRXML.

| <code>visualize({ auth: { ... } }, function (v) { // column name from JRXML (field name by default) var salesColumnName = &quot;sales&#95;fact&#95;ALL.sales&#95;fact&#95;ALL&#95;&#95;store&#95;sales&#95;2013&quot;, report = v.report({ resource: &quot;/public/Samples/Reports/04.&#95;Product&#95;Results&#95;by&#95;Store&#95;Type&#95;Report&quot;, container: &quot;#container&quot;, error: showError }); $(&quot;#changeConditions&quot;).on(&quot;click&quot;, function() { report.updateComponent(salesColumnName, { conditions: &#91; { operator: &quot;greater&quot;, value: 10, backgroundColor: null, font: { color: &quot;FF0000&quot;, bold: true, underline: true, italic: true } }, { operator: &quot;between&quot;, value: &#91;5, 9&#93;, backgroundColor: &quot;00FF00&quot;, font: { color: &quot;0000FF&quot; } } &#93; }) .then(printConditions) .fail(showError); }); function printConditions(component){ console.log(&quot;Conditions: &quot;+ component.conditions); } function showError(err) { alert(err); } });</code> |
|---|

The JIVE UI also supports conditional formatting so that you can change the appearance of a cell's contents based on its value. This example highlights cells in a given column that have a certain value by changing their text color and the cell background color. Note that the column name must be known ahead of time, for example by looking at your JRXML.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { // column name from JRXML (field name by default) var report = jrioClient.report({ resource: &quot;/samples/reports/OrdersTable&quot;, container: &quot;#reportContainer&quot;, error: showError }); $(&quot;#changeConditions&quot;).on(&quot;click&quot;, function() { report.updateComponent(&quot;ORDERID&quot;, { conditions: &#91; { operator: &quot;greater&quot;, value: 10500, backgroundColor: null, font: { color: &quot;FF0000&quot;, bold: true, underline: true, italic: true } }, { operator: &quot;between&quot;, value: &#91;10900, 11000&#93;, backgroundColor: &quot;00FF00&quot;, font: { color: &quot;0000FF&quot; } } &#93; }) .then(printConditions) .fail(showError); }); function printConditions(component){ console.log(&quot;Conditions: &quot;+ component.conditions); } function showError(err) { alert(err); } });</code> |
|---|

This example has a single button that allows the user to apply the conditional formatting when the report is loaded:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;changeConditions&quot;&gt;Change conditions for numeric column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

This example has a single button that allows the user to apply the conditional formatting when the report is loaded:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;changeConditions&quot;&gt;Change conditions for numeric column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Sorting Crosstab Columns

Crosstabs are more complex and do not have as many formatting options. This example shows how to sort the values in a given column of a crosstab (the rows are rearranged). Note that the code is slightly different than Sorting Table Columns.

| <code>visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function (v) { var column2, report = v.report({ resource: &quot;/public/MyReports/crosstabReport&quot;, container: &quot;#container&quot;, events: { reportCompleted: function (status, error) { if (status === &quot;ready&quot;) { var columns = &#95;.filter(report.data().components, function (component) { return component.componentType == &quot;crosstabDataColumn&quot;; }); column2 = columns&#91;1&#93;; console.log(columns); } } }, error: function (err) { alert(err); } }); $(&quot;#sortAsc&quot;).on(&quot;click&quot;, function () { report.updateComponent(column2.id, { sort: { order: &quot;asc&quot; } }).fail(function (e) { alert(e); }); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function () { report.updateComponent(column2.id, { sort: { order: &quot;desc&quot; } }).fail(function (e) { alert(e); }); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function () { report.updateComponent(column2.id, { sort: {} }).fail(function (e) { alert(e); }); }); });</code> |
|---|

Crosstabs are more complex and do not have as many formatting options. This example shows how to sort the values in a given column of a crosstab (the rows are rearranged). Note that the code is slightly different than Sorting Table Columns.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var column2, report = jrioClient.report({ resource: &quot;/samples/reports/crosstabs/OrdersReport&quot;, container: &quot;#reportContainer&quot;, events: { reportCompleted: function(status, error) { if (status === &quot;ready&quot;) { var columns = &#95;.filter(report.data().components, function(component) { return component.componentType == &quot;crosstabDataColumn&quot;; }); column2 = columns&#91;1&#93;; console.log(columns); } } }, error: function(err) { alert(err); } }); $(&quot;#sortAsc&quot;).on(&quot;click&quot;, function () { report.updateComponent(column2.id, { sort: { order: &quot;asc&quot; } }).fail(function(e) { alert(e); }); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function() { report.updateComponent(column2.id, { sort: { order: &quot;desc&quot; } }).fail(function(e) { alert(e); }); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function() { report.updateComponent(column2.id, { sort: {} }).fail(function(e) { alert(e); }); }); });</code> |
|---|

The associated HTML has the buttons to trigger the sorting:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort 2nd column ascending&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort 2nd column descending&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Do not sort on 2nd column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The associated HTML has the buttons to trigger the sorting:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort 2nd column ascending&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort 2nd column descending&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Do not sort on 2nd column&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Sorting Crosstab Rows

This example shows how to sort the values in a given row of a crosstab (the columns are rearranged).

| <code>visualize({ auth: { ... } }, function (v) { var row, report = v.report({ resource: &quot;/public/MyReports/crosstabReport&quot;, container: &quot;#container&quot;, events: { reportCompleted: function (status, error) { if (status === &quot;ready&quot;) { row = &#95;.filter(report.data().components, function (component) { return component.componentType == &quot;crosstabRowGroup&quot;; })&#91;0&#93;; } } }, error: function (err) { alert(err); } }); $(&quot;#sortAsc&quot;).on(&quot;click&quot;, function () { report.updateComponent(row.id, { sort: { order: &quot;asc&quot; } }).fail(function (e) { alert(e); }); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function () { report.updateComponent(row.id, { sort: { order: &quot;desc&quot; } }).fail(function (e) { alert(e); }); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function () { report.updateComponent(row.id, { sort: {} }).fail(function (e) { alert(e); }); }); });</code> |
|---|

This example shows how to sort the values in a given row of a crosstab (the columns are rearranged).

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var row, report = jrioClient.report({ resource: &quot;/samples/reports/crosstabs/OrdersReport&quot;, container: &quot;#reportContainer&quot;, events: { reportCompleted: function(status, error) { if (status === &quot;ready&quot;) { row = &#95;.filter(report.data().components, function(component) { return component.componentType == &quot;crosstabRowGroup&quot;; })&#91;0&#93;; } } }, error: function(err) { alert(err); } });</code><br><code>$(&quot;#sortAsc&quot;).on(&quot;click&quot;, function() { report.updateComponent(row.id, { sort: { order: &quot;asc&quot; } }).fail(function(e) { alert(e); }); }); $(&quot;#sortDesc&quot;).on(&quot;click&quot;, function() { report.updateComponent(row.id, { sort: { order: &quot;desc&quot; } }).fail(function (e) { alert(e); }); }); $(&quot;#sortNone&quot;).on(&quot;click&quot;, function () { report.updateComponent(row.id, { sort: {} }).fail(function(e) { alert(e); }); }); });</code> |
|---|

The associated HTML has the buttons to trigger the sorting:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort rows ascending&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort rows descending&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Do not sort rows&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The associated HTML has the buttons to trigger the sorting:

| <code>&lt;script src=&quot;http://code.jquery.com/jquery-2.1.0.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;sortAsc&quot;&gt;Sort rows ascending&lt;/button&gt; &lt;button id=&quot;sortDesc&quot;&gt;Sort rows descending&lt;/button&gt; &lt;button id=&quot;sortNone&quot;&gt;Do not sort rows&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Implementing Search in Reports

The JIVE UI supports a search capability within the report. The following example relies on a page with a simple search input.

| <code>&lt;input id=&quot;search-query&quot; type=&quot;input&quot; /&gt; &lt;button id=&quot;search-button&quot;&gt;Search&lt;/button&gt; &lt;!--Provide container to render your visualization--&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The JIVE UI supports a search capability within the report. The following example relies on a page with a simple search input.

| <code>&lt;input id=&quot;search-query&quot; type=&quot;input&quot; /&gt; &lt;button id=&quot;search-button&quot;&gt;Search&lt;/button&gt; &lt;!--Provide container to render your visualization--&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

Then you can use the search function to return a list of matches in the report. In this example, the search button triggers the function and passes the search term. It uses the console to display the results, but you can use them to locate the search term in a paginated report.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { //render report from provided resource var report = v.report({ resource: &quot;/public/Samples/Reports/AllAccounts&quot;, error: handleError, container: &quot;#container&quot; }); $(&quot;#search-button&quot;).click(function(){ report .search($(&quot;#search-query&quot;).val()) .done(function(results){ !results.length &amp;&amp; console.log(&quot;The search did not return any results!&quot;); for (var i = 0; i &lt; results.length; i++) { console.log(&quot;found &quot; + results&#91;i&#93;.hitCount + &quot; results on page: #&quot; + results&#91;i&#93;.page); } }) .fail(handleError); }); //show error function handleError(err){ alert(err.message); } });</code> |
|---|

Then you can use the search function to return a list of matches in the report. In this example, the search button triggers the function and passes the search item. It uses the console to display the results, but you can use them to locate the search term in a paginated report.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { //render report from provided resource var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, error: handleError, container: &quot;#reportContainer&quot; }); $(&quot;#search-button&quot;).click(function(){ report .search($(&quot;#search-query&quot;).val()) .done(function(results){ !results.length &amp;&amp; console.log(&quot;The search did not return any results!&quot;); for (var i = 0; i &lt; results.length; i++) { console.log(&quot;found &quot; + results&#91;i&#93;.hitCount + &quot; results on page: #&quot; + results&#91;i&#93;.page); } }) .fail(handleError); }); //show error function handleError(err){ alert(err.message); } });</code> |
|---|

The search function supports several arguments to refine the search:

| <code>$(&quot;#search-button&quot;).click(function(){ report .search({ text: $(&quot;#search-query&quot;).val(), caseSensitive: true, wholeWordsOnly: true }) ...</code> |
|---|

## Providing Bookmarks in Reports

The JIVE UI also supports bookmarks that are embedded within the report. You must create your report with bookmarks, but then Visualize.js can make them available on your page. The following example has a container for the bookmarks and one for the report:

| <code>&lt;div&gt; &lt;h4&gt;Bookmarks&lt;/h4&gt; &lt;div id=&quot;bookmarksContainer&quot;&gt;&lt;/div&gt; &lt;/div&gt; &lt;!--Provide container to render your visualization--&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The JIVE UI also supports bookmarks that are embedded within the report. You must create your report with bookmarks, but then the JasperReports IO JavaScript API can make them available on your page. The following example has a container for the bookmarks and one for the report:

| <code>&lt;div&gt; &lt;h4&gt;Bookmarks&lt;/h4&gt; &lt;div id=&quot;bookmarksContainer&quot;&gt;&lt;/div&gt; &lt;/div&gt; &lt;!--Provide container to render your visualization--&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

Then you need a function to read the bookmarks in the report and place them in the container. A handler then responds to clicks on the bookmarks.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;Organization&#95;1&quot; } }, function (v) { //render report from provided resource var report = v.report({ // resource: &quot;/public/Samples/Reports/AllAccounts&quot;, resource: &quot;/reports/interactive/TableReport&quot;, error: handleError, container: &quot;#container&quot;, events: { bookmarksReady: handleBookmarks } }); //show error function handleError(err){ alert(err.message); } $(&quot;#bookmarksContainer&quot;).on(&quot;click&quot;, &quot;.jr&#95;bookmark&quot;, function(evt) { report.pages({ anchor: $(this).data(&quot;anchor&quot;) }).run(); }); // handle bookmarks function handleBookmarks(bookmarks, container) { var li, ul = $(&quot;&lt;ul/&gt;&quot;); !container &amp;&amp; $(&quot;#bookmarksContainer&quot;).empty(); container = container &#124;&#124; $(&quot;#bookmarksContainer&quot;); $.each(bookmarks, function(i, bookmark) { li = $(&quot;&lt;li&gt;&lt;span class=&#x27;jr&#95;bookmark&#x27; title=&#x27;Anchor: &quot; + bookmark.anchor + &quot;, page: &quot; + bookmark.page + &quot;&#x27; data-anchor=&#x27;&quot; + bookmark.anchor + &quot;&#x27; data-page=&#x27;&quot; + bookmark.page + &quot;&#x27;&gt;&quot; + bookmark.anchor + &quot;&lt;/span&gt;&lt;/li&gt;&quot;); bookmark.bookmarks &amp;&amp; handleBookmarks(bookmark.bookmarks, li); ul.append(li); }); container.append(ul); } });</code> |
|---|

Then you need a function to read the bookmarks in the report and place them in the container. A handler then responds to clicks on the bookmarks.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { //render report from provided resource var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, error: handleError, container: &quot;#reportContainer&quot;, events: { bookmarksReady: handleBookmarks } }); //show error function handleError(err){ alert(err.message); } $(&quot;#bookmarksContainer&quot;).on(&quot;click&quot;, &quot;.jr&#95;bookmark&quot;, function(evt) { report.pages({ anchor: $(this).data(&quot;anchor&quot;) }).run(); }); // handle bookmarks function handleBookmarks(bookmarks, container) { var li, ul = $(&quot;&lt;ul/&gt;&quot;); !container &amp;&amp; $(&quot;#bookmarksContainer&quot;).empty(); container = container &#124;&#124; $(&quot;#bookmarksContainer&quot;); $.each(bookmarks, function(i, bookmark) { li = $(&quot;&lt;li&gt;&lt;span class=&#x27;jr&#95;bookmark&#x27; title=&#x27;Anchor: &quot; + bookmark.anchor + &quot;, page: &quot; + bookmark.page + &quot;&#x27; data-anchor=&#x27;&quot; + bookmark.anchor + &quot;&#x27; data-page=&#x27;&quot; + bookmark.page + &quot;&#x27;&gt;&quot; + bookmark.anchor + &quot;&lt;/span&gt;&lt;/li&gt;&quot;); bookmark.bookmarks &amp;&amp; handleBookmarks(bookmark.bookmarks, li); ul.append(li); }); container.append(ul); } });</code> |
|---|

## Disabling the JIVE UI

The JIVE UI is enabled by default on all reports that support it. When the JIVE UI is disabled, the report is static and neither users nor your script can interact with the report elements. You can disable it in your visualize.report call as shown in the following example:

| <code>visualize({ auth: { ... } }, function (v) { v.report({ resource: &quot;/public/Samples/Reports/RevenueDetailReport&quot;, container: &quot;#reportContainer&quot;, defaultJiveUi: { enabled: false }, error: function (err) { alert(err.message); } }); });</code> |
|---|

The JIVE UI is enabled by default on all reports that support it. When the JIVE UI is disabled, the report is static and neither users nor your script can interact with the report elements. You can disable it in your jrioClient.report call as shown in the following example:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, container: &quot;#reportContainer&quot;, defaultJiveUi: { enabled: false }, error: function (err) { alert(err.message); } }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;p&gt;JIVE UI is disabled on this Visualize.js report:&lt;/p&gt; &lt;div id=&quot;reportContainer&quot;&gt;Loading...&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;p&gt;JIVE UI is disabled on this report:&lt;/p&gt; &lt;div id=&quot;reportContainer&quot;&gt;Loading...&lt;/div&gt;</code> |
|---|
