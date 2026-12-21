# API Reference - dashboard

The `dashboard` function runs dashboards on JasperReports Server and displays the result in a container that you provide. Dashboards are a collection of reports and widgets that you design on the server. Dashboards were entirely redesigned in JasperReports Server 6.0 to provide stunning data displays and seamless integration through Visualize.js.

This chapter contains the following sections:

- Dashboard Properties
- Dashboard Functions
- Dashboard Structure
- Rendering a Dashboard
- Getting the Embed Code of a Dashboard
- Refreshing a Dashboard
- Tracking Completion Status
- Using Dashboard Input Controls
- Using the Dashboard Undo Stack
- Setting Dashboard Hyperlink Options
- Exporting From a Dashboard
- Closing a Dashboard

## Dashboard Properties

The properties structure passed to the `dashboard` function is defined as follows:

| <code>{ &quot;title&quot;: &quot;Dashboard Properties&quot;, &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;JSON Schema describing Dashboard Properties&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;URL of JRS instance&quot; }, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Dashboard resource URI&quot;, &quot;pattern&quot;: &quot;^/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+(/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+)&#42;$&quot; },</code> |
|---|
| <code>&quot;container&quot;: { &quot;oneOf&quot;: &#91; { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot; : true, &quot;description&quot;: &quot;DOM element to render report to&quot; }, { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;CSS selector for container to render report to&quot; } &#93; }, &quot;linkOptions&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Dashboard&#x27;s parameters values&quot;, &quot;properties&quot;: { &quot;beforeRender&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process link - link element pairs.&quot; }, &quot;events&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Backbone-like events object to be applied to JR links&quot;, &quot;additionalProperties&quot; : true } } }, &quot;params&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Dashboard parameter values&quot;, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;array&quot; } }, &quot;report&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Properties for reports inside dashboard&quot;, &quot;additionalProperties&quot;: false, &quot;required&quot;: &#91;&quot;chart&quot;&#93;, &quot;properties&quot;: { &quot;chart&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot;: false, &quot;description&quot;: &quot;Properties of charts inside report&quot;, &quot;properties&quot;: { &quot;animation&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable animation when report is rendered or resized. Disabling animation may increase performance in some cases. For now works only for Highcharts-based charts.&quot; }, &quot;zoom&quot;: { &quot;enum&quot;: &#91;false, &quot;x&quot;, &quot;y&quot;, &quot;xy&quot;&#93;, &quot;description&quot;: &quot;Control zoom feature of chart reports. For now works only for Highcharts-based charts.&quot; } } }, &quot;loadingOverlay&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable report loading overlay&quot;, &quot;default&quot;: true } } } }, &quot;required&quot;: &#91;&quot;server&quot;, &quot;resource&quot;&#93; }</code> |

## Dashboard Functions

The `dashboard` module exposes the following functions:

| <code>define(function () { /&#42;&#42; &#42; @param {Object} properties - Dashboard properties &#42; @constructor &#42;/ function Dashboard(properties){} //Special getters /&#42;&#42; &#42; Get any result after invoking run action &#42; @returns any data which supported by this bi component &#42;/ Dashboard.prototype.data = function(){}; //Actions /&#42;&#42; &#42; Perform main action for bi component. Callbacks will be attached to deferred object. &#42; @param {Function} callback - optional, invoked in case of successful run &#42; @param {Function} errorback - optional, invoked in case of failed run &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.run = function(callback, errorback, always){}; /&#42;&#42; &#42; Render Dashboard to container, previously specified in property. &#42; Clean up all content of container before adding Dashboard&#x27;s content. &#42; @param {Function} callback - optional, invoked in case successful export &#42; @param {Function} errorback - optional, invoked in case of failed export &#42; @param {Function} always - optional, optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.render = function(callback, errorback, always){};</code> |
|---|
| <code>/&#42;&#42; &#42; Refresh Dashboard. &#42; @param {Function} callback - optional, invoked in case of successful refresh &#42; @param {Function} errorback - optional, invoked in case of failed refresh &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.refresh = function(callback, errorback, always){}; /&#42;&#42; &#42; Refresh particular dashboard component. &#42; @param {String} id - dashboard component id &#42; @param {Function} callback - optional, invoked in case of successful refresh &#42; @param {Function} errorback - optional, invoked in case of failed refresh &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.refresh = function(id, callback, errorback, always){}; /&#42;&#42; &#42; Cancel Dashboard execution. &#42; @param {Function} callback - optional, invoked in case of successful cancel &#42; @param {Function} errorback - optional, invoked in case of failed cancel &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.cancel = function(callback, errorback, always){}; /&#42;&#42; &#42; Cancel refresh process of particular dashboard component &#42; @param {String} id - dashboard component id &#42; @param {Function} callback - optional, invoked in case of successful cancel &#42; @param {Function} errorback - optional, invoked in case of failed cancel &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.cancel = function(id, callback, errorback, always){}; /&#42;&#42; &#42; Update dashboard component &#42; @param {Object} component - dashboard component to update, should have id field &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.updateComponent = function(component, callback, errorback, always){}; /&#42;&#42; &#42; Update dashboard component &#42; @param {String} id - dashboard component id &#42; @param {Object} properties - dashboard component&#x27;s properties to update &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Dashboard.prototype.updateComponent = function(id, properties, callback, errorback, always){};</code> |
| <code>/&#42;&#42; &#42; Batch update of dashboard components &#42; @param {Array} components - array of dashboard component objects. Each object should have &#42; a component id. &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Dashboard.prototype.updateComponent = function(components, callback, errorback, always){}; /&#42;&#42; &#42; Cancel all executions, destroy Dashboard representation if any, leave only &#42; properties &#42; @param {Function} callback - optional, invoked in case of successful cleanup &#42; @param {Function} errorback - optional, invoked in case of failed cleanup &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Dashboard.prototype.destroy = function(callback, errorback, always){}; return Dashboard; });</code> |

## Dashboard Structure

The Dashboard Data structure represents the rendered dashboard object manipulated by the dashboard function. Even though it's named "data," it does not contain any data in the dashboard or reports, but rather data about the dashboard. For example, the Dashboard Data structure contains information about the items in the dashboard, called dashlets.

| <code>{ &quot;title&quot;: &quot;Dashboard Data&quot;, &quot;description&quot;: &quot;A JSON Schema describing a Dashboard Data&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;parameters&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Dashboard parameters&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Dashboard parameter properties&quot; } }, &quot;components&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Dashboard components&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Dashboard component properties&quot;, &quot;properties&quot;: {</code> |
|---|
| <code>&quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Unique ID of dashboard component&quot;, &quot;readOnly&quot;: true }, &quot;name&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Unique name of dashboard component&quot;, &quot;readOnly&quot;: true }, &quot;type&quot;: { &quot;oneOf&quot;: &#91;&quot;reportUnit&quot;, &quot;adhocDataView&quot;, &quot;inputControl&quot;, &quot;filterGroup&quot;, &quot;webPageView&quot;, &quot;text&quot;, &quot;crosstab&quot;, &quot;chart&quot;, &quot;table&quot;, &quot;value&quot;&#93;, &quot;description&quot;: &quot;Type of dashboard component&quot;, &quot;readOnly&quot;: true }, &quot;resource&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Resource URI. Null if component has no resource.&quot;, &quot;readOnly&quot;: true }, &quot;position&quot;: { &quot;type&quot;: &#91;&quot;object&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Dashlet position on canvas in abstract units.&quot;, &quot;readOnly&quot;: true, &quot;properties&quot;: { &quot;x&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;minimum&quot;: 0, &quot;description&quot;: &quot;Dashlet X coordinate from top left corner of canvas&quot; }, &quot;y&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;minimum&quot;: 0, &quot;description&quot;: &quot;Dashlet Y coordinate from top left corner of canvas&quot; }, &quot;width&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;minimum&quot;: 0, &quot;description&quot;: &quot;Dashlet width&quot; }, &quot;height&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;minimum&quot;: 0, &quot;description&quot;: &quot;Dashlet height&quot; } } }, &quot;toolbar&quot;: { &quot;type&quot;: &#91;&quot;boolean&quot;, &quot;object&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Whether dashlet toolbar should be shown. Works only if component is a dashlet and can have toolbar&quot;, &quot;properties&quot;: { &quot;maximize&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Whether maximize button should be shown in dashlet toolbar.&quot; }, &quot;refresh&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Whether refresh button should be shown in dashlet toolbar.&quot; } } }, &quot;interactive&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enabled/disabled interactivity on particular component&quot;, &quot;default&quot;: true }, &quot;maximized&quot;: { &quot;type&quot;: &#91;&quot;boolean&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Maximized/minimized state of a component. Works only if component is a dashlet&quot; }, &quot;pagination&quot;: { &quot;type&quot;: &#91;&quot;boolean&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Show/hide pagination control for visualizations. Control will be hidden in any case if visualization has only one page&quot; } } } } } }</code> |

## Rendering a Dashboard

To run a dashboard on the server and render it in Visualize.js, create a dashboard object and set its properties. Like rendering a report, the resource property determines which dashboard to run, and the container property determines where it appears on your page.

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, success: function() { console.log(&quot;dashboard rendered&quot;); }, error: function(e) { alert(e); } });</code> |
|---|

The following code example shows how to define a dashboard ahead of time, then render it at a later time.

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, runImmediately: false }); dashboard .run() .done(function() { this .container(&quot;#container&quot;) .render() .done(function() { console.log(&quot;dashboard rendered&quot;); }) .fail(function(e) { alert(e); }); }) .fail(function(e) { alert(e); });</code> |
|---|

By listening for the *dashboardCompleted* event, you can give information or take action when a dashboard finishes rendering. For more information, see Tracking Completion Status.

## Getting the Embed Code of a Dashboard

As of JasperReports Server 7.9, the server can provide the code to embed any dashboard displayed in the Dashboard Designer. This lets you browse the repository, preview the dashboard, and get its basic embed code. You can paste this code directly in your application, and then edit it for your needs. You can also open the dashboard's embed code in JSFiddle to see the effect of your edits in real time, then copy the final code from JSFiddle.

**To copy the embed code of a dashboard**

1. Log into JasperReports Server and browse the repository to find the dashboard you want to embed.
2. View the dashboard so that it is displayed in the server's Dashboard Designer.
3. Click the ![](images/js-viewer-icon-embedcode-16ccc9.png) icon in the menu bar to view the embed code.
4. The Dashboard Embed Code dialog shows you the Visualize.js code and a preview of the dashboard as it is currently saved. Select **Copy Code** to copy the entire code block to your clipboard. You can also highlight selected parts of the code and use Ctrl-C (Command-C on Mac OS), for example if you want only the main function.

| ![](images/js-dashboard-getembedcode-412c03.png) |
|---|
| *Figure 2: The Embed Code of a Dashboard* |

The code sample includes comments where you can enter credentials for authentication. You should also change the name of the container to match the one in your application.

5. Alternatively, select **Open in JSFiddle** to load the same code into a new Fiddle, an online JavaScript viewer and interactive editor. This lets you modify the JavaScript or HTML, and add CSS if desired, then see the results in real time.

If you have write permission to the dashboard, you can switch to editing mode and still get the embed code at any time. Regardless of when you get the embed code, Visualize.js always displays the latest saved version of a dashboard, as determined by the repository URL in the embed code.

When displayed through Visualize.js, the elements of a dashboard, called dashlets, include the ![](images/vz-icon-chartselector-cbc885.png) icon that allows users to switch between table, crosstab, and chart type, though not all chart types work with the data in a given dashlet. This selector changes the appearance of the dashlet in the user's current session, but the changes can't be saved. For every new session, Visualize.js displays the default appearance of the entire dashboard.

## Refreshing a Dashboard

You can order the refresh or re-render of the dashboard, as well as cancel the refresh if necessary, for example if it takes too long.

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, runImmediately: false }); dashboard.run().done(function() { setTimeout(function() { var dfd = dashboard.refresh(); // cancel refresh if it&#x27;s still running after 2 seconds setTimeout(function() { if (dfd.state() === &quot;pending&quot;) { dashboard.cancel(); } }, 2000); }, 10000); });</code> |
|---|

## Tracking Completion Status

By listening for the `dashboardCompleted` event, you can give information or take action when a dashboard finishes rendering.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, events: { dashboardCompleted: function() { alert(&quot;Dashboard is ready!&quot;); } }, error: function(error) { alert(error); }, }); });</code> |
|---|

## Using Dashboard Input Controls

Like reports, dashboard can have input controls, also called filters, to change the values of what is displayed.

Visualize.js dashboard input controls are rendered directly by the server. If a dashboard includes input controls, the dashboard is rendered with a small panel of corresponding UI widgets. When you embed the dashboard, it contains the interface that allows users to set input controls.

You can also set input controls programmatically; for example you might update a dashboard based on other events in your web application. Input controls are called parameters within Visualize.js dashboards. To set input controls programmatically, you must first discover the list of available parameters:

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, success: function() { console.log(&quot;dashboard parameters - &quot; + this.data().parameters); }, error: function(e) { alert(e); } });</code> |
|---|

Then you read their values, modify them, and set new values. The dashboard then renders with the new input parameter values:

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, params: { Country: &#91;&quot;USA&quot;, &quot;Mexico&quot;, &quot;Canada&quot;&#93; }, error: function(e) { alert(e); } }); dashboard.params(); // returns { Country: &#91;&quot;USA&quot;, &quot;Mexico&quot;, &quot;Canada&quot;&#93; } ... dashboard.params({ month: &#91;&quot;2&quot;&#93; }).run(); dashboard.params(); // returns { month: &#91;&quot;2&quot;&#93; }</code> |
|---|

Parameters are always sent as arrays of quoted string values, even if there is only one value, such as `["USA"]`. This is also the case even for single value input such as numerical, boolean, or date/time inputs. You must also use the array syntax for single-select values as well as multi-select parameters with only one selection. No matter what the type of input, always set its value to an array of quoted strings.

The following values have special meanings:

- `""` – An empty string, a valid value for text input and some selectors.
- `"~NULL~"` – Indicates a NULL value (absence of any value), and matches a field that has a NULL value, for example if it has never been initialized.
- `"~NOTHING~"` – Indicates the lack of a selection. The meaning depends on the type of parameter:

    - In multi-select parameters, this is equivalent to indicating that nothing is deselected, thus all are selected.
    - In a single-select non-mandatory parameter, this corresponds to no selection (displayed as `---`).
    - In a single-select mandatory parameter, the lack of selection makes it revert to its default value.

In the following example, a button resets the parameters to their default values by sending an empty parameter set (`params({})`). First the HTML to define the container and the button:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button&gt;Reset params&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

And then the JavaScript to perform the action:

| <code>function handleError(e) { alert(e); } visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function (v) { var dashboard = v.dashboard({ resource: &quot;/public/Samples/Dashboards/1.&#95;Supermart&#95;Dashboard&quot;, error: handleError, container: &quot;#container&quot;, params: { Store&#95;Country: &#91;&quot;Mexico&quot;&#93;, } }); $(&quot;button&quot;).click(function() { dashboard.params({}).run(); }); });</code> |
|---|

In another example, the script initializes the parameters and the HTML displays a button when they're ready to be applied:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;br/&gt; &lt;button disabled&gt;Apply params&lt;/button&gt; &lt;br/&gt;&lt;br/&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

And then the JavaScript to initialize the parameters and enable the button for the user:

| <code>function handleError(e) { alert(e); } visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function (v) { var initialParams = { Country: &#91;&quot;USA&quot;, &quot;Canada&quot;&#93; }; var dashboard = v.dashboard({ resource: &quot;/public/Samples/Dashboards/3.2&#95;Inventory&#95;Metrics&quot;, container: &quot;#container&quot;, error: handleError, params: initialParams, success: function() { $(&quot;button&quot;).prop(&quot;disabled&quot;, false); buildParamsInput(); } });</code> |
|---|
| <code>function buildParamsInput() { var params = dashboard.data().parameters; for (var i = params.length-1; i &gt;= 0; i--) { var $el = $(&quot;&lt;div&gt;&quot; + params&#91;i&#93;.id + &quot;: &lt;input type=&#x27;text&#x27; data-paramId=&#x27;&quot; + params&#91;i&#93;.id + &quot;&#x27;/&gt;&lt;/div&gt;&quot;); $(&quot;body&quot;).prepend($el); $el.find(&quot;input&quot;).val(dashboard.params()&#91;params&#91;i&#93;.id&#93;); } } $(&quot;button&quot;).on(&quot;click&quot;, function() { var params = {}; $(&quot;&#91;data-paramId&#93;&quot;).each(function() { params&#91;$(this).attr(&quot;data-paramId&quot;)&#93; = $(this).val().indexOf(&quot;&#91;&quot;) &gt; -1 ? JSON.parse($(this).val()) : &#91;$(this).val()&#93;; }); $(&quot;button&quot;).prop(&quot;disabled&quot;, true); dashboard.params(params).run() .fail(handleError) .always(function() { $(&quot;button&quot;).prop(&quot;disabled&quot;, false); }); }); });</code> |

You can create any number of user interfaces, database lookups, or your own calculations to provide the values of parameters. Your parameters could be based on 3rd party API calls that get triggered from other parts of the page or other pages in your app. When your dashboards can respond to dynamic events, they become truly embedded and much more relevant to the user.

## Using the Dashboard Undo Stack

Visualize.js dashboards provide undo and redo functionality. After users interact with input controls and modify the data on the dashboard, they may want to return to their initial dashboard state. With the undo and redo events and actions, you can allow your users to navigate their data more easily in dashboards.

Visualize.js dashboards support the following actions:

- Undo – Reverts the input controls to next older set of values and updates the dashboard contents accordingly; available after at least one change to input controls.
- Redo – Reverts the input controls to next newer set of values and updates the dashboard contents accordingly; available after at least one undo action.
- Undo All – Reverts the input controls to their initial set of values and updates the dashboard contents accordingly; available when there is an older set of values that hasn't been undone.

In order to implement undo and redo actions, you must also use event listeners to know when undo and redo events become available. For example, before the user has made any changes to input controls, no actions are possible. Redo is only possible after the user performs an undo or undo-all action.

In the following example, the HTML has a table to display the input control values and buttons to perform the undo and redo actions:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;table id=&quot;params&quot;&gt; &lt;tr&gt; &lt;td&gt;Parameter ID&lt;/td&gt; &lt;td&gt;Set value&lt;/td&gt; &lt;/tr&gt; &lt;/table&gt; &lt;br/&gt; &lt;button id=&quot;apply&quot; disabled&gt;Apply params&lt;/button&gt; &lt;button id=&quot;undo&quot; disabled&gt;Undo&lt;/button&gt; &lt;button id=&quot;undoAll&quot; disabled&gt;Undo All&lt;/button&gt; &lt;button id=&quot;redo&quot; disabled&gt;Redo&lt;/button&gt; &lt;br/&gt; &lt;br/&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The CSS sets the size of the container to be large enough for a dashboard, and sets the table heading color for visibility:

| <code>#container { width: 1000px; height: 700px; } th { background-color: blue; }</code> |
|---|

The JavaScript has listeners for the `canUndo` and `canRedo` events in order to set the visibility of the undo and redo buttons. When the buttons are enabled and the user clicks on one, the code takes the corresponding action then displays the ids and values of the input controls in the table. By combining the event listeners and actions, the page allows the user to step backward and forward through various sets of input controls in the dashboard.

| <code>visualize({ auth: {... } }, function(v) { var dashboard = v.dashboard({ resource: &quot;/public/Samples/Dashboards/2.&#95;Performance&#95;Summary&#95;Dashboard&quot;, container: &quot;#container&quot;, error: handleError, success: function() { $(&quot;#apply&quot;).prop(&quot;disabled&quot;, false); buildParamsInput(); }, events: { canUndo: function(val) { $(&quot;#undo&quot;).prop(&quot;disabled&quot;, !val); $(&quot;#undoAll&quot;).prop(&quot;disabled&quot;, !val); }, canRedo: function(val) { $(&quot;#redo&quot;).prop(&quot;disabled&quot;, !val); } } }) $(&quot;#undo&quot;).on(&quot;click&quot;, function() { dashboard.undoParams().fail(handleError); }); $(&quot;#undoAll&quot;).on(&quot;click&quot;, function() { dashboard.undoAllParams().fail(handleError); }); $(&quot;#redo&quot;).on(&quot;click&quot;, function() { dashboard.redoParams().fail(handleError); }); $(&quot;#apply&quot;).on(&quot;click&quot;, function() { var params = {}; $(&quot;&#91;data-paramId&#93;&quot;).each(function() { params&#91;$(this).attr(&quot;data-paramId&quot;)&#93; = $(this).val().indexOf(&quot;&#91;&quot;) &gt; -1 ? JSON.parse($(this).val()) : &#91;$(this).val()&#93;; }); $(&quot;#apply&quot;).prop(&quot;disabled&quot;, true); dashboard.params(params).run() .fail(handleError) .always(function() { $(&quot;#apply&quot;).prop(&quot;disabled&quot;, false); fillWithValues(); }); }); function buildParamsInput() { var params = dashboard.data().parameters; for (var i = params.length - 1; i &gt;= 0; i--) { var $el = $(&quot;&lt;tr&gt;&lt;td&gt;&quot; + params&#91;i&#93;.id + &quot;&lt;/td&gt;&lt;td&gt;&lt;input type=&#x27;text&#x27; data-paramId=&#x27;&quot; + params&#91;i&#93;.id + &quot;&#x27;/&gt;&lt;/td&gt;&lt;/tr&gt;&quot;); $(&quot;#params&quot;).append($el); $el.find(&quot;input&quot;).val(params&#91;i&#93;.value); } } function handleError(e) { alert(e); } });</code> |
|---|

## Setting Dashboard Hyperlink Options

Visualize.js provides several types of hyperlinks to handle most use cases:

- Reference – The reference link indicates an external source that is identified by a normal URL. The only expression required is the hyperlink reference expression. It's possible to specify additional parameters for this hyperlink type.
- LocalAnchor – To point to a local anchor means to create a link between two locations into the same document. It can be used, for example, to link the titles of a summary to the chapters to which they refer. To define the local anchor, it is necessary to specify a hyperlink anchor expression, which will have to produce a valid anchor name. It's possible to specify additional parameters for this hyperlink type.
- LocalPage – If instead of pointing to an anchor you want to point to a specific current report page, you need to create a LocalPage link. In this case, it is necessary to specify the page number you are pointing to by means of a hyperlink page expression (the expression has to return an Integer object). It's possible to specify additional parameters for this hyperlink type.
- RemoteAnchor – If you want to point to a particular anchor that resides in an external document, you use the RemoteAnchor link. In this case, the URL of the external file pointed to will have to be specified in the Hyperlink Reference Expression field, and the name of the anchor will have to be specified in the Hyperlink Anchor Expression field. It's possible to specify additional parameters for this hyperlink type.
- RemotePage – This link allows you to point to a particular page of an external document. Similarly, in this case the URL of the external file pointed to, will have to be specified in the Hyperlink Reference Expression field, and the page number will have to be specified by means of the hyperlink page expression. Some export formats have no support for hypertext links. It's possible to specify additional parameters for this hyperlink type.
- ReportExecution – This type of hyperlink is used to implement drill-down. Page and anchor can be specified for the hyperlink type as well as additional special parameters such as `_report`, `_anchor`, `_page`, `_output`.
- AdHocExecution – This type of hyperlink represents an information about clicked point on chart reports generated from AdHoc Charts. It exposes names of measures and values of dimensions as parameters.
- Custom Hyperlink Type – A type of hyperlink that you can define entirely.

And there are several types of link targets:

- Self – This is the default setting. It opens the link in the current window.
- Blank – Opens the target in a new window. Used for output formats such as HTML and PDF
- Top – Opens the target in the current window but outside any frames. Used for output formats such as HTML and PDF.
- Parent – Opens the target in the parent window (if available). Used for output formats such as HTML and PDF.
- Frame name – Always opens the target in the specified frame.

The following table shows the new default action for each combination of link and target:

| Type \\ Targets | Self | Blank | Top | Parent |
|---|---|---|---|---|
| Reference<br>(points to an external resource) | Referenced URL is opened in an iframe on top of the report. | Referenced url is opened in new tab. | Referenced url is opened in same window. | Referenced url is opened in parent frame for reports generated from AdHoc Charts. |
| ReportExecution<br>(points to JasperReports report) | Referenced report is opened in same place through Viz.js (if hyperlink points to the same report, it's just gets updated with params/page/anchor). | Referenced report is opened in new tab. | Referenced report is opened in top frame (same window). | Referenced report is opened in parent frame. |
| LocalAnchor<br>(points to an anchor in current report) | Anchor is opened in same place through Viz.js. | Referenced report anchor is opened in new browser tab. | Referenced report anchor is opened in top frame (same window). | Referenced report anchor is opened in parent frame. |
| LocalPage<br>(points to a page in current report) | Page is opened in same place through Viz.js. | Referenced report page is opened in new browser tab. | Referenced report page is opened in top frame (same window). | Referenced report page is opened in parent frame. |
| RemoteAnchor<br>(points to an anchor in remote document) | Since remote anchor could be a link to resources like PDF or HTML, we have to open it in an iframe on top of the report. | Referenced report anchor is opened in new browser tab. | Referenced report anchor is opened in top frame (same window). | Referenced report anchor is opened in parent frame. |
| RemotePage<br>(points to a page in remote document) | Since remote page could be a link to resources like PDF or HTML we have to open it in an iframe on top of the report. | Referenced report page is opened in new browser tab. | Referenced report page is opened in top frame (same window). | Referenced report page is opened in parent frame. |
| AdHocExecution | The hyperlink provides parameters, which are exposed to Filter Manager for additional wiring (beyond the scope of this document). |   |   |   |

The following code samples demonstrate the default handling of hyperlinks and the effect of defining overrides that remove the default handling. First the HTML for some buttons:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;btn1&quot;&gt;Extend default hyperlink behavior&lt;/button&gt; &lt;button id=&quot;btn2&quot;&gt;Disable hyperlink click events&lt;/button&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

And now some hyperlink overrides:

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { var dashboard = v.dashboard({ resource: &quot;/public/Dashboard&#95;with&#95;different&#95;hyperlinks&#95;with&#95;self&#95;target&quot;, container: &quot;#container&quot;, error: function(e) { alert(e); } }); document.querySelector(&quot;#btn1&quot;).addEventListener(&quot;click&quot;, function() { dashboard.linkOptions({ events: { click: function(ev, link, defaultHandler) { alert(&quot;before default handler&quot;); defaultHandler(); alert(&quot;after default handler&quot;); }} }).run(); });</code> |
|---|
| <code>document.querySelector(&quot;#btn2&quot;).addEventListener(&quot;click&quot;, function() { dashboard.linkOptions({ events: { click: function(ev, link, defaultHandler) { alert(&quot;default handler will not be called&quot;); }} }).run(); }); });</code> |

However, if your dashboards are designed for custom drill-down, you can still define custom link handling so your users can access more reports and more data. Be sure to modify your code to handle all three function parameters for `function(ev, link, default)`, as shown in this updated code sample:

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(showCursor); }, events: { &quot;click&quot;: function(ev, link, default){ if (link.type == &quot;ReportExecution&quot;) { if (&quot;monthNumber&quot; in link.parameters) { v(&quot;#drill-down&quot;).report({ resource: link.parameters.&#95;report, params: { monthNumber: &#91;link.parameters.monthNumber&#93; } }); } } }} } }); function showCursor(pair){ var el = pair.element; el.style.cursor = &quot;pointer&quot;; }</code> |
|---|

## Exporting From a Dashboard

Like a report, you can export a dashboard by invoking its `export` function and specifying the `outputFormat` and `detailed` property. You must wait until the dashboard's `run` action has completed and returns success before starting the export. The following export types and formats are supported:

- Screenshot: `"pdf", "png", "docx", "pptx", "odt"`
- Detailed: `"pdf", "xlsx" "csv", "docx", "rtf" "odt" "ods" " Excel" "pptx"`

In the following examples, the HTML page has a container for the dashboard and a button for the export, and the CSS configures a simple loading animation:

| <code>&lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;button&quot;&gt;Export&lt;/button&gt; &lt;div id=&quot;container&quot;&gt; &lt;div id=&quot;dashboard&quot;&gt; &lt;div&gt;&lt;p class=&quot;loader&quot;&gt;Loading...&lt;/p&gt;&lt;/div&gt; &lt;/div&gt; &lt;/div&gt;</code> |
|---|

CSS:

| <code>#container { width: 1110px; height: 630px; } /&#42; You can replace the following with your own custom loading indicator &#42;/ @import &quot;compass/css3&quot;; @keyframes fadeIn { from { opacity: 0; } } .loader{ position: relative; top: 50px; right: 250px; font: italic bold 1.2em/1 Bodoni, serif; color: #555; text-align: center; animation: fadeIn 1s infinite alternate; }</code> |
|---|

The `detailed` property determines the export type. You can define the `detailed` property as follows:

- For the detailed export type - `detailed: true`
- For the screenshot export type - `detailed: false`

The default value is `false`. If you do not provide any value for the `detailed` property, it is considered false (default) and the dashboard gets exported as a screenshot.

In the first JavaScript example below, the button exports the PDF of the dashboard in the detailed export type, however the button is disabled until the dashboard has finished running and returned success. When the button is enabled and clicked, the export function is called with the `"pdf"` format in the detailed export type. When the export is ready, the PDF file is made available to download in the browser.

| <code>visualize({ auth: { ... } }, function(v) { var dashboard = v.dashboard({ resource: &quot;/public/Samples/Dashboards/3.2&#95;Inventory&#95;Metrics&quot;, container: &quot;#container&quot;, success: function() { button.removeAttribute(&quot;disabled&quot;); }, error: function(error) { console.log(error); } }); // Export button handler. $(&quot;button&quot;).click(function() { dashboard.export({ outputFormat: &quot;pdf&quot;, detailed: true }, // Export success callback. function(link) { console.log(&#x27;link add&#x27;, link); var url = link.href ? link.href : link; window.location.href = url; }, // Export error callback. function(error) { console.log(error); }); }); });</code> |
|---|

Visualize.js also exposes the list of available export formats. The following example uses this list to build a drop-down selector of export formats, and the chosen format is passed to the export function when the Export button is clicked.

To get the list of all supported export formats, use the following functions:

- For the detailed export type: v.dashboard.detailedExportFormats
- For the screenshot export type: v.dashboard.exportFormats

This example uses the function for the screenshot export type. This example uses the same HTML and CSS code shown above.

| <code>visualize({ auth: { ... } }, function(v) { var $select = buildControl(&quot;Export to: &quot;, v.dashboard.exportFormats), $button = $(&quot;#button&quot;), dashboard = v.dashboard({ resource: &quot;/public/Samples/Dashboards/3.2&#95;Inventory&#95;Metrics&quot;, container: &quot;#container&quot;, success: function() { button.removeAttribute(&quot;disabled&quot;); }, error: function(error) { console.log(error); } }); // Export button handler. $button.click(function() { var selectedFormat = $select.val(); dashboard.export({ outputFormat: selectedFormat }, // Export success callback. function(link) { console.log(&#x27;link add&#x27;, link); var url = link.href ? link.href : link; window.location.href = url; }, // Export error callback. function(error) { console.log(error); }); }); // Builds drop-down selector with the list of supported export formats. function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function(memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name).replace(&quot;{options}&quot;, buildOptions(options)); var $control = $(content); $control.insertBefore($(&quot;#button&quot;)); return $($control&#91;1&#93;); } });</code> |
|---|

## Closing a Dashboard

When you want to reuse a container for other contents and free the dashboard resources, use the `destroy` function to close it.

| <code>var dashboard = v.dashboard({ resource: &quot;/public/test&#95;dashboard&quot;, container: &quot;#container&quot; }); dashboard.destroy();</code> |
|---|
