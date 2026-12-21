# API Reference -  inputControls

The `inputControls` function prepares and displays the input controls, also known as the filters, of a report. Your users interact with the controls to submit input when running reports.

Visualize.js supports much simpler input controls that are rendered directly by the server. All you need to do is specify the report resource and a container destination, and the server generates the UI interface that allows the user to select or enter values. You can then change the appearance of the input controls through CSS as necessary.

The previous mechanism of creating your own input control structures in JavaScript is still available to create custom input control interfaces. When creating custom input controls, your code can retrieve the input control data and generate your own input control UI interface.

This chapter contains the following sections:

- Input Control Properties
- Input Control Functions
- Embedding Input Controls
- Handling Input Control Events
- Resetting Input Control Values
- Embedded Input Control Styles
- Custom Input Controls

## Input Control Properties

The properties structure passed to the `inputControls` function is defined as follows:

| <code>{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Url to JRS instance.&quot; }, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;URI of resource with input controls.&quot;, &quot;pattern&quot;: &quot;^/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;-+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+(/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;-+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+)&#42;$&quot; }, &quot;params&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Parameters for input controls.&quot;, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;array&quot; } }, &quot;container&quot;: { &quot;oneOf&quot;: &#91;{ &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot; : true, &quot;description&quot;: &quot;DOM element to render report to&quot; }, { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;CSS selector for container to render report to.&quot; }&#93; } }, &quot;required&quot;: &#91;&quot;server&quot;, &quot;resource&quot;&#93; }</code> |
|---|

## Input Control Functions

The `InputControls` function exposes the following functions:

| <code>define(function () { /&#42;&#42; &#42; Constructor. Takes properties as argument. &#42; @param properties - map of properties. &#42;/ function InputControls(properties){}; /&#42;&#42; &#42; Get/Set &#x27;resource&#x27; property - URI of resource with input controls. &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ InputControls.prototype.resource = function(value){}; /&#42;&#42; &#42; Get/Set &#x27;params&#x27; property - Parameters for input controls. &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ InputControls.prototype.params = function(value){}; /&#42;&#42; &#42; Attaches event handlers to some specific events. &#42; New events overwrite old ones. &#42; @param {Object} events - object containing event names as keys &#42; and event handlers as values &#42; @return {InputControls} input controls - current InputControls &#42; instance (allows chaining) &#42;/ Report.prototype.events = function(events){}; /&#42;&#42; &#42; Reset input controls current state. &#42; @param {Function} callback - optional, invoked in case successful export &#42; @param {Function} errorback - optional, invoked in case of failed export &#42; @param {Function} always - optional, optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.reset = function(){}; return InputControls; });</code> |
|---|

## Embedding Input Controls

When you display and use input controls, the server generates the UI widgets for all of the input controls of a report; you specify the container where you want to embed them.

If desired, it is still possible to generate your own UI widgets for each input control, as done in some previous versions; see Custom Input Controls. Previously written JavaScript that created custom input controls still work.

In the simplest embedding case, you specify the URI of the report resource and a container. Only the input controls for the designated report are embedded in the container. The input controls appear on your page as standard selection boxes and drop-down selectors that the user can interact with and choose new values. The following example shows the HTML and corresponding JavaScript:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;inputContainer&quot;&gt;&lt;/div&gt; visualize({ auth: { ... } }, function (v) { var inputControls = v.inputControls({ resource: &quot;/public/Samples/Reports/Cascading&#95;Report&#95;2&#95;Updated&quot;, container: &quot;#inputContainer&quot;, error: function (err) { console.error(err); } }); });</code> |
|---|

Of course, you can add styles to determine the shape and placement of your input controls container, as shown in the following CSS sample. If you wish to change the appearance of the embedded controls *within* the container, see Embedded Input Control Styles.

| <code>#inputContainer { width: 300px; padding-left: 50px; }</code> |
|---|

The following is a more realistic example that shows how to embed both the report and its input controls into separate containers on your page. The page also provides a button to run the report after the user has made changes to input controls:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;script type=&#x27;text/javascript&#x27; src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;inputContainer&quot; style=&quot;width:300px&quot;&gt;&lt;/div&gt; &lt;button id=&quot;run&quot;&gt; Run &lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

The JavaScript embeds the report and the input controls in their respective containers, then it handles the button click to read the current values of the input controls (called `parameters` in this instance) and run the report using those values:

| <code>var inputControls=&quot;&quot;; visualize({ auth: { ... } }, function(v) { var resourceUri = &quot;/public/Samples/Reports/ProfitDetailReport&quot;; //render report from resource var report = v.report({ resource: resourceUri, container: &quot;#reportContainer&quot; }); //render input controls from resource inputControls= v.inputControls({ resource: resourceUri, container: &quot;#inputContainer&quot;, error: function(err) { console.error(err); }, success: function(data) { console.log(data) } }); //run report again using paramaters from input control $(&quot;#run&quot;).click( function(){ console.log(inputControls.data().parameters) inputControls.run(null, function(e) { }); var params = inputControls.data().parameters; report.params(params).run() }); });</code> |
|---|

In most cases, your input controls will come from the same report that you are running. As in the example above, the URI for the report and the input controls is the same report resource. However, it is possible to use input controls from a different report, as long as the values from those input controls are compatible with the target report. Because input controls are ultimately used to create the query that fetches data for a report, the input controls of one report are compatible with another report if they are based on the same data source or Domain.

For example, you might have two or more reports based on the same data source and embed the input controls from only one of them. You could then use the one set of input controls to update all of the reports simultaneously.

## Handling Input Control Events

Because the input controls are separate from the report, events provide a way for you to make them work together or provide additional information. The `inputControls` instance generates a change event after the user interactively sets or selects a new input control value using the UI widgets.

The most common use is to listen for input control change events in order to run the associated report with the new input control values. In this example, the HTML sample has the report and input controls containers side by side in a row (styles or CSS not shown):

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div class=&quot;container&quot;&gt; &lt;div class=&quot;row&quot;&gt; &lt;div class=&quot;col-lg-6&quot;&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt; &lt;/div&gt; &lt;div class=&quot;col-lg-6&quot;&gt; &lt;div id=&quot;inputContainer&quot;&gt;&lt;/div&gt; &lt;/div&gt; &lt;/div&gt;</code> |
|---|

Then, the JavaScript embeds the report and the input controls in their respective containers and adds a listener for change events. If there is no error, the input control values (called `params` in this instance) are taken from the event and used to run the report again. This is a very common pattern when using input controls:

| <code>visualize({ auth: { ... } }, function (v) { var resourceUri = &quot;/public/Samples/Reports/Cascading&#95;Report&#95;2&#95;Updated&quot;; var report = v.report({ resource: resourceUri, container: &quot;#reportContainer&quot; }); var inputControls = v.inputControls({ resource: resourceUri, container: &quot;#inputContainer&quot;, events: { change: function(params, error){ if (!error){ report.params(params).run(); } } } }); });</code> |
|---|

Another use for change events is to update other parts of your page based on the value of an input control. Such a mechanism could be used to update the title above a report, after the report is updated with a change of input controls.

In the following example, the change event triggers an update to text that displays the current value of an input control. The HTML has a placeholder for the text:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;inputContainer&quot;&gt;&lt;/div&gt; &lt;div id=&quot;myText&quot; &gt; &lt;span&gt;Selection: &lt;/span&gt; &lt;strong id=&#x27;output&#x27;&gt;&lt;/strong&gt; &lt;/div&gt;</code> |
|---|

The CSS hides the text at first:

| <code>#inputContainer { width:200px; } #myText { display:none }</code> |
|---|

And the JavaScript catches the input control change event, then extracts the value of a given parameter to display it:

| <code>visualize({ auth: {... } }, function (v) { v.inputControls({ container: &quot;#inputContainer&quot;, resource: &quot;/public/Samples/Reports/06g.ProfitDetailReport&quot;, error: function (err) { alert(err); }, events: { change : function(params) { $(&quot;#myText&quot;).show(); $(&quot;#output&quot;).text(params&#91;&#x27;ProductFamily&#x27;&#93;.join(&#x27;, &#x27;)); } } }); });</code> |
|---|

The change event can also be used to check whether the input controls entered by the user passed validation checks. Validation is defined on the server and ensures that values entered by the user are of the expected type or within a given range. The following example shows an event handler that checks the validation result:

| <code>events: { change : function(state, validationResult) { if (validationResult) { console.log(validationResult) } else { console.log(state) } } }</code> |
|---|

## Resetting Input Control Values

`inputControls` provides a function to reset all input control values to their default values. When the reset function is invoked, the display of the input controls refreshes to show their default values, that is, the initial state of the input controls before the user made any changes.

The following example has buttons to run the report and also to reset input controls. The HTML sample has the containers and buttons that are needed:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;script type=&#x27;text/javascript&#x27; src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;inputContainer&quot; style=&quot;width:300px&quot;&gt;&lt;/div&gt; &lt;button id=&quot;run&quot;&gt; Run &lt;/button&gt; &lt;button id=&quot;reset&quot;&gt; Reset &lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

The corresponding JavaScript invokes the reset function when the button is clicked, and then it runs the report as well again:

| <code>var inputControls=&quot;&quot;; visualize({ auth: { ... } }, function(v) { var resourceUri = &quot;/public/Samples/Reports/ProfitDetailReport&quot;; //render report from resource var report = v.report({ resource: resourceUri, container: &quot;#reportContainer&quot; }); //render input controls from resource inputControls= v.inputControls({ resource: resourceUri, container: &quot;#inputContainer&quot;, error: function(err) { console.error(err); }, success: function(data) { console.log(data) } }); function runReport(){ console.log(inputControls.data().parameters) inputControls.run(null, function(e) { }); var params = inputControls.data().parameters; report.params(params).run() } //run report again using paramaters from input controls $(&quot;#run&quot;).click(runReport); //reset parameters in input controls then run report again $(&quot;#reset&quot;).click( function(){ console.log(&quot;Params before reset: &quot;, inputControls.params()) inputControls.reset().done(runReport); }); });</code> |
|---|

## Embedded Input Control Styles

With the embedded input controls, the server generates all of the UI widgets within your container. These UI widgets all have a standard look and feel that is controlled by CSS also generated by the server. If you wish to change the appearance of the generated input controls, you can add your own CSS with the proper class names.

In the following simple example, the HTML has a container and the JavaScript uses it for the input controls:

| <code>&lt;script src=&quot;http://localhost:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;inputContainer&quot; style=&quot;width:300px&quot;&gt;&lt;/div&gt; visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function (v) { var inputControls = v.inputControls({ resource: &quot;/public/viz/Adhoc/Ad&#95;Hoc&#95;View&#95;All&#95;filters&#95;Report&quot;, container: &quot;#inputContainer&quot;, error: function (err) { console.error(err); } }); });</code> |
|---|

The following CSS will change the text color of the label of the boolean input control:

| <code>#inputContainer .jr-mInput-boolean-label { color: #218c00; }</code> |
|---|

The following list shows the CSS base classes and secondary class names for the labels of each kind of input control embedded by the server. Use these in your CSS rules as shown in the example above to change the appearance of your labels.

| <code>#inputContainer .jr-mInputControlBoolean .jr-mInput-boolean-label #inputContainer .jr-mInputControlSingleValueText .jr-mInput-label #inputContainer .jr-mInputControlSingleValueDate .jr-mInput-label #inputContainer .jr-mInputControlSingleValueTime .jr-mInput-label #inputContainer .jr-mInputControlSingleValueDatetime .jr-mInput-label #inputContainer .jr-mInputControlSingleValueNumber .jr-mInput-label #inputContainer .jr-mInputControlSingleSelect .jr-mInput-label #inputContainer .jr-mInputControlMultiSelect .jr-mInput-label #inputContainer .jr-mInputControlSingleSelectRadio .jr-mInput-label #inputContainer .jr-mInputControlMultiSelectCheckbox .jr-mInput-label</code> |
|---|

If you want to change the style of other elements in the server's embedded input control UI, you can find the corresponding CSS classes and redefine them. To find the CSS classes, write the JavaScript to embed your input controls, then test the page in a browser. Use your browser's code inspector to look at each element of the generated input controls and locate the CSS rules that apply to it. The code inspector shows you the classes and often lets you modify values to preview the look and feel that you want to create.

## Custom Input Controls

In the sections above, the UI widgets for embedded input controls are generated by the server and displayed in a given container. An alternate way to create input controls for your reports in visualize.js is to retrieve the input control values and analyze their structure so you can create your own UI widgets. These are called custom input controls.

Custom input controls require more JavaScript coding, and might be specific to a given report's input controls. In addition, handling cascading input controls is more complex and requires you to listen for change events that update the input control structure. The following sections explain how to implement custom input controls.

### Input Control Structure

The data() for InputControls is an array of InputControl objects, with the structure shown in this example:

| <code>&#91; { &quot;id&quot;:&quot;Cascading&#95;name&#95;single&#95;select&quot;, &quot;label&quot;:&quot;Cascading name single select&quot;, &quot;mandatory&quot;:&quot;true&quot;, &quot;readOnly&quot;:&quot;false&quot;, &quot;type&quot;:&quot;singleSelect&quot;, &quot;uri&quot;:&quot;repo:/reports/samples/Cascading&#95;multi&#95;select&#95;report&#95;files/Cascading&#95;name&#95;single&#95;select&quot;, &quot;visible&quot;:&quot;true&quot;, &quot;masterDependencies&quot;: { &quot;controlId&quot;: &#91; &quot;Country&#95;multi&#95;select&quot;, &quot;Cascading&#95;state&#95;multi&#95;select&quot; &#93; }, &quot;slaveDependencies&quot;:null, &quot;validationRules&quot;: &#91; { &quot;mandatoryValidationRule&quot; : { &quot;errorMessage&quot; : &quot;This field is mandatory so you must enter data.&quot; } } &#93;,</code> |
|---|
| <code>&quot;state&quot;: { &quot;uri&quot;: &quot;/reports/samples/Cascading&#95;multi&#95;select&#95;report&#95;files/Cascading&#95;name&#95;single&#95;select&quot;, &quot;id&quot;: &quot;Cascading&#95;name&#95;single&#95;select&quot;, &quot;value&quot;: null, &quot;options&quot;: &#91; { &quot;selected&quot;: false, &quot;label&quot;: &quot;A &amp; U Jaramillo Telecommunications, Inc&quot;, &quot;value&quot;: &quot;A &amp; U Jaramillo Telecommunications, Inc&quot; } &#93; } }, .... &#93;</code> |

### Fetching Input Control Data

The data being output here has the input control structure shown in the previous section:

| <code>visualize(function(v){ var ic = v.inputControls({ resource: &quot;/public/ReportWithControls&quot;, success: function(data) { console.log(data); } }); });</code> |
|---|

This example shows an alternate way of fetching input controls:

| <code>(new InputControls({ server: &quot;http://localhost:8080/jasperserver-pro&quot;, resource: &quot;/public/my&#95;report&quot;, params: { &quot;Country&#95;multi&#95;select&quot;:&#91;&quot;Mexico&quot;&#93;, &quot;Cascading&#95;state&#95;multi&#95;select&quot;:&#91;&quot;Guerrero&quot;, &quot;Sinaloa&quot;&#93; } })).run(function(inputControlsArray){ // results here })</code> |
|---|

### Creating Input Control Widgets

This example retrieves the input controls of a report and parses the structure to create drop-down menus of values for each control:

| <code>visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } },function(v) { v.inputControls({ resource: &quot;/public/Samples/Reports/16g.InteractiveSalesReport&quot;, success: function (controls) { controls.forEach(buildControl); }, error: function (err) { alert(err); } }); function buildControl(control) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option.value); }, &quot;&quot;) } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, control.label) .replace(&quot;{options}&quot;, buildOptions(control.state.options)); $(&quot;#container&quot;).append($(content)); } });</code> |
|---|

### Cascading Input Controls

In order to implement cascading input controls, you must implement a change listener on the parent control and use it to trigger an update on the dependent control:

| <code>var reportUri = &quot;/public/Samples/Reports/Cascading&#95;Report&#95;2&#95;Updated&quot;; visualize({ auth: { name: &quot;superuser&quot;, password: &quot;superuser&quot; } }, function (v) { var inputControls = v.inputControls({ resource: reportUri, success: renderInputControls }); var report = v.report({ resource: reportUri, container: &quot;#container&quot; }); $(&quot;#productFamilySelector&quot;).on(&quot;change&quot;, function() { report.params({ &quot;Product&#95;Family&quot;: &#91;$(this).val()&#93; }).run(); }); });</code> |
|---|
| <code>function renderInputControls(data) { var productFamilyInputControl = &#95;.findWhere(data, {id: &quot;Product&#95;Family&quot;}); var select = $(&quot;#productFamilySelector&quot;); &#95;.each(productFamilyInputControl.state.options, function(option) { select.append(&quot;&lt;option &quot; + (option.selected ? &quot;selected&quot; : &quot;&quot;) + &quot; value=&#x27;&quot; + option.value + &quot;&#x27;&gt;&quot; + option.label + &quot;&lt;/option&gt;&quot;); }); }</code> |

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://underscorejs.org/underscore-min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;productFamilySelector&quot;&gt;&lt;/select&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

### Reusing Input Control Instances

Input controls are meant to be dynamic and modified by users. By using the inputControls.params function, you can update the values of input controls and then update the corresponding report.

| <code>var inputControls = new InputControls({ server: &quot;http://localhost:8080/jasperserver-pro&quot;, resource: &quot;/public/my&#95;report&quot; }); // call 1 inputControls.params({ &quot;Country&#95;multi&#95;select&quot;: &#91;&quot;Mexico&quot;&#93; }).run(doSomethingWithResultFunction); ... // call 2 after some time inputControls.params({ &quot;Country&#95;multi&#95;select&quot;: &#91;&quot;USA&quot;&#93; }).run(doSomethingWithResultFunction);</code> |
|---|

### Reusing Input Control Data

You can store the data from the `inputControls` function and access the data() structure at a later time:

| <code>var call = (new InputControls({ server: &quot;http://localhost:8080/jasperserver-pro&quot;, resource: &quot;/public/my&#95;report&quot; })).run(function(inputControlsArray){ // data() available here }); // at this point call.data() will return null until the run callback is called. call.data() === null // -&gt; true ... // if some data was obtained earlier, it accessible via data() var inputControlsArray = call.data();</code> |
|---|
