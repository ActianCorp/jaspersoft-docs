# JavaScript API Reference - report

The `report` function runs reports on JasperReports Server on the JasperReports IO reporting service and displays the result in a container that you provide. This chapter describes how to render a report in Visualize.js. using the JasperReports IO JavaScript API.

The report function also supports more advanced customizations of hyperlinks and interactivity that are described in subsequent chapters:

- [JavaScript API Usage - Hyperlinks](javascript-api-usage-hyperlinks.md)
- [JavaScript API Usage - Interactive Reports](javascript-api-usage-interactive-reports.md)

This chapter contains the following sections:

- Report Properties
- Report Functions
- Report Structure
- Rendering a Report
- Getting the Embed Code of a Report
- Setting Report Parameters
- Saving a Report
- Rendering Multiple Reports
- Resizing a Report
- Setting Report Pagination
- Creating Pagination Controls (Next/Previous)
- Creating Pagination Controls (Range)
- Exporting From a Report
- Exporting Data From a Report
- Refreshing a Report
- Canceling Report Execution
- Discovering Available Charts and Formats

## Report Properties

The properties structure passed to the `report` function is defined as follows:

| <code>{ &quot;title&quot;: &quot;Report Properties&quot;, &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;A JSON Schema describing a Report Properties&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;URL of JRS instance.&quot; }, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Report resource URI.&quot;, &quot;pattern&quot;: &quot;^/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;-+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+(/&#91;^/~!#&#92;&#92;$%^&#124;&#92;&#92;s`@&amp;&#42;()&#92;&#92;-+={}&#92;&#92;&#91;&#92;&#92;&#93;:;&#92;&quot;&#x27;&lt;&gt;,?/&#92;&#92;&#124;&#92;&#92;&#92;&#92;&#93;+)&#42;$&quot; }, &quot;container&quot;: { &quot;oneOf&quot;: &#91; { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot; : true, &quot;description&quot;: &quot;DOM element to render report to&quot; }, { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;CSS selector for container to render report to.&quot; } &#93; }, &quot;params&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Report&#x27;s parameters values&quot;, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;array&quot; } }, &quot;pages&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;integer&quot;, &quot;object&quot;&#93;, &quot;description&quot;: &quot;Range of report&#x27;s pages or single report page&quot;, &quot;pattern&quot;: &quot;^&#91;1-9&#93;&#92;&#92;d&#42;(&#92;&#92;-&#92;&#92;d+)?$&quot;, &quot;properties&quot;: { &quot;pages&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;integer&quot;&#93;, &quot;description&quot;: &quot;Range of report&#x27;s pages or single report page&quot;, &quot;pattern&quot;: &quot;^&#91;1-9&#93;&#92;&#92;d&#42;(&#92;&#92;-&#92;&#92;d+)?$&quot;, &quot;default&quot;: 1, &quot;minimum&quot;: 1 }, &quot;anchor&quot;: { &quot;type&quot;: &#91;&quot;string&quot;&#93;, &quot;description&quot;: &quot;Report anchor&quot; } }, &quot;default&quot;: 1, &quot;minimum&quot;: 1 },</code> |
|---|
| <code>&quot;scale&quot; : { &quot;default&quot;: &quot;container&quot;, &quot;oneOf&quot; : &#91; { &quot;type&quot;: &quot;number&quot;, &quot;minimum&quot; : 0, &quot;exclusiveMinimum&quot;: true, &quot;description&quot; : &quot;Scale factor&quot; }, { &quot;enum&quot;: &#91;&quot;container&quot;, &quot;width&quot;, &quot;height&quot;&#93;, &quot;default&quot;: &quot;container&quot;, &quot;description&quot; : &quot;Scale strategy&quot; } &#93; }, &quot;defaultJiveUi&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Default JIVE UI options.&quot;, &quot;properties&quot;: { &quot;enabled&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable default JIVE UI.&quot;, &quot;default&quot;: &quot;true&quot; } } }, &quot;isolateDom&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Isolate report in iframe.&quot;, &quot;default&quot;: &quot;false&quot; }, &quot;linkOptions&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Report&#x27;s parameters values&quot;, &quot;properties&quot;: { &quot;beforeRender&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process link - link element pairs.&quot; }, &quot;events&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Backbone-like events object to be applied to JR links&quot;, &quot;additionalProperties&quot; : true } } }, &quot;ignorePagination&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Control if report will be split into separate pages&quot;, &quot;default&quot;: false },</code> |
| <code>&quot;autoresize&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Automatically resize report on browser window resize&quot;, &quot;default&quot;: true }, &quot;chart&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot;: false, &quot;description&quot;: &quot;Properties of charts inside report&quot;, &quot;properties&quot;: { &quot;animation&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable animation when report is rendered or resized. Disabling animation may increase performance in some cases. For now works only for Highcharts-based charts.&quot; }, &quot;zoom&quot;: { &quot;enum&quot;: &#91;false, &quot;x&quot;, &quot;y&quot;, &quot;xy&quot;&#93;, &quot;description&quot;: &quot;Control zoom feature of chart reports. For now works only for Highcharts-based charts.&quot; } } }, &quot;loadingOverlay&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable report loading overlay&quot;, &quot;default&quot;: true }, &quot;scrollToTop&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable scrolling to top after report rendering&quot;, &quot;default&quot;: true }, &quot;showAdhocChartTitle&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable showing Ad Hoc chart reports title&quot;, &quot;default&quot;: true } }, &quot;required&quot;: &#91;&quot;server&quot;, &quot;resource&quot;&#93; }</code> |

| ![](images/note-icon-ns-d6bc53.png) | When setting a container for Visualize.js, the container element must not be a script element, or an element must not contain script tags for the security reasons. |
|---|---|

The properties structure passed to the `report` function is defined as follows:

| <code>{ &quot;title&quot;: &quot;Report Properties&quot;, &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;A JSON Schema describing a Report Properties&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;URL of JRS instance.&quot; }, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Report resource URI.&quot; }, &quot;container&quot;: { &quot;oneOf&quot;: &#91; { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot; : true, &quot;description&quot;: &quot;DOM element to render report to&quot; }, { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;CSS selector for container to render report to.&quot; } &#93; }, &quot;params&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Report&#x27;s parameters values&quot;, &quot;additionalProperties&quot;: { &quot;type&quot;: &quot;array&quot; } }, &quot;pages&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;integer&quot;, &quot;object&quot;&#93;, &quot;description&quot;: &quot;Range of report&#x27;s pages or single report page&quot;, &quot;pattern&quot;: &quot;^&#91;1-9&#93;&#92;&#92;d&#42;(&#92;&#92;-&#92;&#92;d+)?$&quot;, &quot;properties&quot;: { &quot;pages&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;integer&quot;&#93;, &quot;description&quot;: &quot;Range of report&#x27;s pages or single report page&quot;, &quot;pattern&quot;: &quot;^&#91;1-9&#93;&#92;&#92;d&#42;(&#92;&#92;-&#92;&#92;d+)?$&quot;, &quot;minimum&quot;: 1 }, &quot;anchor&quot;: { &quot;type&quot;: &#91;&quot;string&quot;&#93;, &quot;description&quot;: &quot;Report anchor&quot; } }, &quot;default&quot;: 1, &quot;minimum&quot;: 1 }, &quot;scale&quot; : { &quot;default&quot;: &quot;container&quot;, &quot;oneOf&quot; : &#91; { &quot;type&quot;: &quot;number&quot;, &quot;minimum&quot; : 0, &quot;exclusiveMinimum&quot;: true, &quot;description&quot; : &quot;Scale factor&quot; }, { &quot;enum&quot;: &#91;&quot;container&quot;, &quot;width&quot;, &quot;height&quot;&#93;, &quot;default&quot;: &quot;container&quot;, &quot;description&quot; : &quot;Scale strategy&quot; } &#93; }, &quot;defaultJiveUi&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Default JIVE UI options.&quot;, &quot;properties&quot;: { &quot;enabled&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable default JIVE UI.&quot;, &quot;default&quot;: &quot;true&quot; }, &quot;floatingTableHeadersEnabled&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable table floating headers.&quot;, &quot;default&quot;: &quot;false&quot; }, &quot;floatingCrosstabHeadersEnabled&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable crosstab floating header.&quot;, &quot;default&quot;: &quot;false&quot; } } }, &quot;isolateDom&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Isolate report in iframe.&quot;, &quot;default&quot;: &quot;false&quot; }, &quot;linkOptions&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Report&#x27;s parameters values&quot;, &quot;properties&quot;: { &quot;beforeRender&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process link - link element pairs.&quot; }, &quot;events&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Backbone-like events object to be applied to JR links&quot;, &quot;additionalProperties&quot; : true } } }, &quot;ignorePagination&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Control if report will be split into separate pages&quot; }, &quot;reportLocale&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;The locale to use for the report&quot; }, &quot;reportTimeZone&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;The time zone to use for the report&quot;</code><br><code>}, &quot;autoresize&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Automatically resize report on browser window resize&quot;, &quot;default&quot;: true }, &quot;chart&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;additionalProperties&quot;: false, &quot;description&quot;: &quot;Properties of charts inside report&quot;, &quot;properties&quot;: { &quot;animation&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable animation when report is rendered or resized. Disabling animation may increase performance in some cases. For now works only for Highcharts-based charts.&quot; }, &quot;zoom&quot;: { &quot;enum&quot;: &#91;false, &quot;x&quot;, &quot;y&quot;, &quot;xy&quot;&#93;, &quot;description&quot;: &quot;Control zoom feature of chart reports. For now works only for Highcharts-based charts.&quot; } } }, &quot;loadingOverlay&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable report loading overlay&quot;, &quot;default&quot;: true }, &quot;scrollToTop&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable scrolling to top after report rendering&quot;, &quot;default&quot;: true }, &quot;showAdhocChartTitle&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Enable/disable showing Ad Hoc chart reports title&quot;, &quot;default&quot;: true } }, &quot;required&quot;: &#91;&quot;server&quot;, &quot;resource&quot;&#93; }</code> |
|---|

## Report Functions

The `report` function exposes the following functions:

| <code>define(function () { /&#42;&#42; &#42; @param {Object} properties - report properties &#42; @constructor &#42;/ function Report(properties){} /&#42;&#42; &#42; Setters and Getters are functions around &#42; schema for bi component at ./schema/ReportSchema.json &#42; Each setter returns pointer to &#x27;this&#x27; to provide chainable API &#42;/ /&#42;&#42; &#42; Get any result after invoking run action, &#x27;null&#x27; by default &#42; @returns any data which supported by this bi component &#42;/ Report.prototype.data = function(){}; /&#42;&#42; &#42; Attaches event handlers to some specific events. &#42; New events overwrite old ones. &#42; @param {Object} events - object containing event names as keys and event handlers as values &#42; @return {Report} report - current Report instance (allows chaining) &#42;/ Report.prototype.events = function(events){}; //Actions /&#42;&#42; &#42; Perform main action for bi component &#42; Callbacks will be attached to deferred object. &#42; @param {Function} callback - optional, invoked in case of successful run &#42; @param {Function} errorback - optional, invoked in case of failed run &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.run = function(callback, errorback, always){}; /&#42;&#42; &#42; Render report to container, previously specified in property. &#42; Clean up all content of container before adding Report&#x27;s content &#42; @param {Function} callback - optional, invoked in case successful export &#42; @param {Function} errorback - optional, invoked in case of failed export &#42; @param {Function} always - optional, optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.render = function(callback, errorback, always){}; /&#42;&#42; &#42; Refresh report execution &#42; @param {Function} callback - optional, invoked in case of successful refresh &#42; @param {Function} errorback - optional, invoked in case of failed refresh &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.refresh = function(callback, errorback, always){}; /&#42;&#42; &#42; Cancel report execution &#42; @param {Function} callback - optional, invoked in case of successful cancel &#42; @param {Function} errorback - optional, invoked in case of failed cancel &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.cancel = function(callback, errorback, always){}; /&#42;&#42; &#42; Update report&#x27;s component &#42; @param {Object} component - jive component to update, should have id field &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.updateComponent = function(component, callback, errorback, always){}; /&#42;&#42; &#42; Update report&#x27;s component &#42; @param {String} id - jive component id &#42; @param {Object} properties - jive component&#x27;s properties to update &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.updateComponent = function(id, properties, callback, errorback, always){}; /&#42;&#42; &#42; Save JIVE components state &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.save = function(callback, errorback, always){}; /&#42;&#42; &#42; Save JIVE components state as new report &#42; @param {Object} options - resource information (i.e. folderUri, label, description, overwrite flag) &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.save = function(options, callback, errorback, always){}; /&#42;&#42; &#42; Undo previous JIVE component update &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.undo = function(callback, errorback, always){}; /&#42;&#42; &#42; Reset report to initial state &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.undoAll = function(callback, errorback, always){}; /&#42;&#42; &#42; Redo next JIVE component update &#42; @param {Function} callback - optional, invoked in case of successful update &#42; @param {Function} errorback - optional, invoked in case of failed update &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.redo = function(callback, errorback, always){}; /&#42;&#42; &#42; Export report to specific format, execute only after report run action is finished &#42; @param {ExportOptions} exportOptions - export options &#42; @param {Function} callback - optional, invoked with link object &#42; @param {Function} errorback - optional, invoked in case of failed export &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.export = function(exportOptions, callback, errorback, always){}; /&#42;&#42; &#42; Cancel all execution, destroy report representation if any, leave only &#42; properties &#42; @param {Function} callback - optional, invoked in case of successful cleanup &#42; @param {Function} errorback - optional, invoked in case of failed cleanup &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return {Deferred} dfd &#42;/ Report.prototype.destroy = function(callback, errorback, always){}; /&#42;&#42; &#42; Resize report to container size. For Ad Hoc Chart based report will fill all container. &#42; For other reports if scale is set to &quot;container&quot;, &quot;width&quot; or &quot;height&quot; will fit container maintaining scale factor. &#42; For other scale factors nothing will happen. &#42; @param {Function} callback - optional, invoked in case of successful resize &#42; @param {Function} errorback - optional, invoked in case of failed resize &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.resize = function(callback, errorback, always){}; /&#42;&#42; &#42; Search for text content through all pages in report &#42; @param {String} query - text content to search through all report&#x27;s pages &#42; @param {Function} callback - optional, invoked in case of successful resize &#42; @param {Function} errorback - optional, invoked in case of failed resize &#42; @param {Function} always - optional, invoked optional, invoked always &#42; @return{Deferred} dfd &#42;/ Report.prototype.search = function(query, callback, errorback, always){}; return Report; });</code> |
|---|

## Report Structure

The Report Data structure represents the rendered report object manipulated by the report function. Even though it is named "data", it does not contain report data, but rather the data about the report. For example, it contains information about the pages and bookmarks in the report.

The report structure also contains other components described elsewhere:

- The definitions of hyperlinks and how to work with them is explained in [Customizing Links](javascript-api-usage-hyperlinks.md)
- Details of the Jaspersoft Interactive Viewer and Editor (JIVE UI) are explained in [Interacting With JIVE UI Components](javascript-api-usage-interactive-reports.md).

| <code>{ &quot;title&quot;: &quot;Report Data&quot;, &quot;description&quot;: &quot;A JSON Schema describing a Report Data&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;totalPages&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Report&#x27;s page total count&quot; }, &quot;links&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Links extracted from markup, so their quantity depends on pages you have requested&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/jrLink&quot; } }, &quot;bookmarks&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Report&#x27;s bookmarks. Quantity depends on current page&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/bookmark&quot; } }, &quot;reportParts&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Report&#x27;s parts. Quantity depends on current page&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/reportPart&quot; } }, &quot;components&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Components in report, their quantity depends on pages you have requested&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;JIVE components data&quot; } } }, &quot;definitions&quot;: { &quot;bookmark&quot;:{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;page&quot;: &quot;number&quot;, &quot;anchor&quot;: &quot;string&quot;, &quot;bookmarks&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/bookmark&quot; } } } }, &quot;reportPart&quot;:{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;page&quot;: &quot;number&quot;, &quot;name&quot;: &quot;string&quot; } }, &quot;jrLink&quot;: { // see chapter on hyperlinks } } }</code> |
|---|

The Report Data structure represents the rendered report object manipulated by the report function. Even though it is named "data," it does not contain report data, but rather the data about the report. For example, it contains information about the pages and bookmarks in the report.

The report structure also contains other components described elsewhere:

- The definitions of hyperlinks and how to work with them is explained in [Customizing Links](javascript-api-usage-hyperlinks.md)
- Details of the Jaspersoft Interactive Viewer and Editor (JIVE UI) are explained in [Interacting With JIVE UI Components](javascript-api-usage-interactive-reports.md).

| <code>{ &quot;title&quot;: &quot;Report Data&quot;, &quot;description&quot;: &quot;A JSON Schema describing a Report Data&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;totalPages&quot;: { &quot;type&quot;: &quot;number&quot;, &quot;description&quot;: &quot;Report&#x27;s page total count&quot; }, &quot;links&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Links extracted from markup, so their quantity depends on pages you have requested&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/jrLink&quot; } }, &quot;bookmarks&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Report&#x27;s bookmarks. Quantity depends on current page&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/bookmark&quot; } }, &quot;reportParts&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Report&#x27;s parts. Quantity depends on current page&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/reportPart&quot; } }, &quot;components&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Components in report, their quantity depends on pages you have requested&quot;, &quot;items&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;JIVE components data&quot; } } }, &quot;definitions&quot;: { &quot;bookmark&quot;:{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;page&quot;: &quot;number&quot;, &quot;anchor&quot;: &quot;string&quot;, &quot;bookmarks&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;items&quot;: { &quot;$ref&quot;: &quot;#/definitions/bookmark&quot; } } } }, &quot;reportPart&quot;:{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;page&quot;: &quot;number&quot;, &quot;name&quot;: &quot;string&quot; } }, &quot;jrLink&quot;: { // see chapter on hyperlinks } } }</code> |
|---|

## Rendering a Report

To run a report on the server and render it in Visualize.js, create a report object and set its properties. The server and resource properties determine which report to run, and the container property determines where it appears on your page.

| <code>var report = v.report({ server: &quot;http://bi.example.com:8080/jasperserver-pro&quot;, resource: &quot;/public/Sample/MyReport&quot;, container: &quot;#container&quot; });</code> |
|---|

To run a report on the server and render it with JasperReports IO Javascript API, load the jrio.js script, configure the JasperReports IO client object to point to the JasperReports IO REST service and to the needed Javascript files and theme, and then call the report function providing the URI of the report to run, and the container where it should be rendered on your page.

The following code example shows how to display a report that the user selects from a list.

| <code>jrio.config({ server : &quot;http://bi.example.com:8080/jrio&quot;, scripts : &quot;https://bi.example.com/jrio-client/optimized-scripts&quot;, theme: { href: &quot;https://bi.example.com/jrio-client/themes/default&quot; }, locale: &quot;en&#95;US&quot; }); jrio(function(jrioClient) { var report, selector = document.getElementById(&quot;selected&#95;resource&quot;); selector.addEventListener(&quot;change&quot;, function() { report = createReport(selector.value); }); report = createReport(selector.value); function createReport(uri) { return jrioClient.report({ resource: uri, container: &quot;#reportContainer&quot;, error: failHandler }); } function failHandler(err) { alert(err); } });</code> |
|---|

The following code example shows how to display a report that the user selects from a list.

| <code>visualize({ auth: { ... } }, function (v) { //render report from provided resource v(&quot;#container&quot;).report({ resource: $(&quot;#selected&#95;resource&quot;).val(), error: handleError }); $(&quot;#selected&#95;resource&quot;).change(function () { //clean container $(&quot;#container&quot;).html(&quot;&quot;); //render report from another resource v(&quot;#container&quot;).report({ resource: $(&quot;#selected&#95;resource&quot;).val(), error:handleError }); }); //enable report chooser $(&#x27;:disabled&#x27;).prop(&#x27;disabled&#x27;, false); //show error function handleError(err){ alert(err.message); } });</code> |
|---|

The HTML page that displays the report uses a static list of reports in a drop-down selector, but otherwise needs only a container element.

| <code>&lt;!--Provide the URL to visualize.js--&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selected&#95;resource&quot; disabled=&quot;true&quot; name=&quot;report&quot;&gt; &lt;option value=&quot;/public/Samples/Reports/1.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;&gt;Geographic Results by Segment&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/2&#95;Sales&#95;Mix&#95;by&#95;Demographic&#95;Report&quot;&gt;Sales Mix by Demographic&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/3&#95;Store&#95;Segment&#95;Performance&#95;Report&quot;&gt;Store Segment Performance&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/04.&#95;Product&#95;Results&#95;by&#95;Store&#95;Type&#95;Report&quot;&gt;Product Results by Store Type&lt;/option&gt; &lt;/select&gt; &lt;!--Provide a container to render your visualization--&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The HTML page that displays the report uses a static list of reports in a drop-down selector, but otherwise needs only a container element.

| <code>&lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jrio-client/optimized-scripts/jrio.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selected&#95;resource&quot; name=&quot;report&quot;&gt; &lt;option value=&quot;/samples/reports/TableReport&quot;&gt;Table Report&lt;/option&gt; &lt;option value=&quot;/samples/reports/highcharts/HighchartsChart&quot;&gt;Highcharts&lt;/option&gt; &lt;/select&gt; &lt;!--Provide container to render your visualization--&gt; &lt;div id=&quot;reportContainer&quot;/&gt;</code> |
|---|

## Getting the Embed Code of a Report

As of JasperReports Server 7.9, the server can provide the code to embed any report displayed in the report viewer. This lets you browse the repository, preview a report, and get its basic embed code. You can paste this code directly in your application, and then edit it for your needs. You can also open the report's embed code in JSFiddle to see the effect of your edits in real time, then copy the final code from JSFiddle.

**To copy the embed code of a report**

1. Log into JasperReports Server and browse the repository to find the report you want to embed.
2. Run the report to view its output in the server's report viewer.
3. Click the ![](images/js-viewer-icon-embedcode-16ccc9.png) icon in the menu bar to view the embed code.
4. The Report Embed Code dialog shows you the Visualize.js code and a preview of the report as it is currently saved. Select **Copy Code** to copy the entire code block to your clipboard. You can also highlight selected parts of the code and use Ctrl-C (Command-C on Mac OS), for example if you want only the main function.

| ![](images/js-report-getembedcode-3ffb0d.png) |
|---|
| *Figure 1: The Embed Code of a Report* |

The code sample includes comments where you can enter credentials for authentication. You should also change the name of the container to match the one in your application.

5. Alternatively, select **Open in JSFiddle** to load the same code into a new Fiddle, an online JavaScript viewer and interactive editor. This lets you modify the JavaScript or HTML, and add CSS if desired, then see the results in real time.

Before or after copying the embed code, you can fine-tune the report within the viewer, for example sorting a table colum or changing the chart type. Save your changes to make them available to others. Visualize.js always displays the latest saved version of a report, as determined by the repository URL in the embed code.

When displayed through Visualize.js, a report with a chart includes the ![](images/js-viewer-icon-chartselector-5bfaec.png) icon in the top left corner that allows users to switch between chart types, though not all chart types work with the data in a given report. This selector changes the chart in the user's current session, but the changes can't be saved. For every new session, Visualize.js displays the default appearance of the chart in the report.

## Setting Report Parameters

To set or change the parameter values, update the `params` object of the report properties and invoke the `run` function again.

| <code>// update report with new parameters report .params({ &quot;Country&quot;: &#91;&quot;USA&quot;&#93; }) .run(); ... // later in code console.log(report.params()); // console log output: {&quot;Country&quot;: &#91;&quot;USA&quot;&#93; }</code> |
|---|

The example above is trivial, but the power of Visualize.js the JasperReports IO JavaScript API comes from this simple code. You can create any number of user interfaces, database lookups, or your own calculations to provide the values of parameters. Your parameters could be based on 3rd party API calls that get triggered from other parts of the page or other pages in your app. When your reports can respond to dynamic events, they are seamlessly embedded and much more relevant to the user.

Here are further guidelines for setting parameters:

- If a report has required parameters, you must set them in the report object of the initial call, otherwise you'll get an error. For more information, see [Catching Report Errors](javascript-api-reference-errors.md).

- Parameters are always sent as arrays of quoted string values, even if there is only one value, such as `["USA"]` in the example above. This is also the case even for single value input such as numerical, boolean, or date/time inputs. You must also use the array syntax for single-select values as well as multi-select parameters with only one selection. No matter what the type of input, always set its value to an array of quoted strings.
- The following values have special meanings:

    - `""` – An empty string, a valid value for text input and some selectors.
    - `"~NULL~"` – Indicates a NULL value (absence of any value), and matches a field that has a NULL value, for example if it has never been initialized.
    - `"~NOTHING~"` – Indicates the lack of a selection. In multi-select parameters, this is equivalent to indicating that nothing is deselected, thus all are selected. In a single-select non-mandatory parameter, this corresponds to no selection (displayed as `---`). In a single-select mandatory parameter, the lack of selection makes it revert to its default value.

## Saving a Report

Once you change the report parameters, you can save the new report in the repository. You can invoke the `report.save` function without parameters to overwrite the current report. You can also specify a new name or a new folder to save as a different report. The authenticated user must have write permission to the report or to the folder.

| <code>report.save(); report.save({folderUri:&quot;/public&quot;, label:&quot;Some report label&quot;, description:&quot;Some report description&quot;, overwrite:true});</code> |
|---|

The following schema describes the parameters to the `report.save` function:

| <code>{ &quot;title&quot;: &quot;Report save options&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;folderUri&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;The URI of a folder to save a report&quot;, &quot;pattern&quot;: &quot;^/.+&quot; }, &quot;label&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Report resource label&quot; }, &quot;description&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Report resource description&quot; }, &quot;overwrite&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;If true and there is a resource with the same name, then the resource will be overwritten&quot;, &quot;default&quot;: &quot;false&quot; } }, &quot;required&quot;: &#91;&quot;folderUri&quot;&#93; }</code> |
|---|

## Rendering Multiple Reports

JavaScript Example:

| <code>visualize({ auth: { ... } }, function (v) { var reportsToLoad = &#91; &quot;/public/Samples/Reports/AllAccounts&quot;, &quot;/public/Samples/Reports/01.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;, &quot;/public/Samples/Reports/Cascading&#95;Report&#95;2&#95;Updated&quot;, &quot;/public/Samples/Reports/07g.RevenueDetailReport&quot; &#93;; $.each(reportsToLoad, function (index, uri) { var container = &quot;#container&quot; + (index + 1); v(container).report({ resource: uri, success: function () { console.log(&quot;loaded: &quot; + (index + 1)); }, error: function (err) { alert(err.message); } }); }); });</code> |
|---|

JavaScript Example:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var reportsToLoad = &#91; &quot;/samples/reports/TableReport&quot;, &quot;/samples/reports/highcharts/HighchartsChart&quot;, &quot;/samples/reports/cvc/Figures&quot;, &quot;/samples/reports/OrdersTable&quot; &#93;; $.each(reportsToLoad, function (index, uri) { var container = &quot;#container&quot; + (index + 1); jrioClient(container).report({ resource: uri, success: function () { console.log(&quot;loaded: &quot; + (index + 1)); }, error: function (err) { alert(err.message); } }); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://ajax.googleapis.com/ajax/libs/jquery/1.8.0/jquery.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.0/jquery-ui.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;table class=&quot;sample&quot;&gt; &lt;tr&gt; &lt;td id=&quot;container1&quot;&gt;&lt;/td&gt; &lt;td id=&quot;container2&quot;&gt;&lt;/td&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td id=&quot;container3&quot;&gt;&lt;/td&gt; &lt;td id=&quot;container4&quot;&gt;&lt;/td&gt; &lt;/tr&gt; &lt;/table&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://ajax.googleapis.com/ajax/libs/jquery/1.8.0/jquery.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.0/jquery-ui.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;table class=&quot;sample&quot;&gt; &lt;tr&gt; &lt;td id=&quot;container1&quot;&gt;&lt;/td&gt; &lt;td id=&quot;container2&quot;&gt;&lt;/td&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td id=&quot;container3&quot;&gt;&lt;/td&gt; &lt;td id=&quot;container4&quot;&gt;&lt;/td&gt; &lt;/tr&gt; &lt;/table&gt;</code> |
|---|

Associated CSS:

| <code>html, body { } table.sample { width: 100%; } td#c1, td#c2, td#c3, td#c4 { width: 50%; }</code> |
|---|

## Resizing a Report

When rendering a report, by default it is scaled to fit in the container you specify. When users resize their window, reports will change so that they fit to the new size of the container. This section explains several ways to change the size of a rendered report.

To set a different scaling factor when rendering a report, specify its `scale` property:

- `container` – The report is scaled to fully fit within the container, both in width and height. If the container has a different aspect ratio, there will be white space in the dimension where the container is larger. This is the default scaling behavior when the `scale` property is not specified.
- `width` – The report is scaled to fit within the width of the container. If the report is taller than the container, users will need to scroll vertically to see the entire report.
- `height` – The report is scaled to fit within the height of the container. If the report is wider than the container, users will need to scroll horizontally to see the entire report.
- Scale factor – A decimal value greater than 0, with 1 being equivalent to 100%. A value between 0 and 1 reduces the report from its normal size, and a value greater than 1 enlarges it. If either or both dimensions of the scaled report are larger than the container, users will need to scroll to see the entire report.

In every case, the entire report is scaled in both directions by the same amount, you cannot change the aspect ratio of tables and crosstab elements.

For example, to initialize the report to half-size (50%), specify the following scale:

| <code>var report = v.report({ resource: &quot;/public/Sample&quot;, container: &quot;#reportContainer&quot;, scale: 0.5 });</code> |
|---|

For example, to initialize the report to half-size (50%), specify the following scale:

| <code>var report = jrioClient.report({ resource: &quot;/public/Sample&quot;, container: &quot;#reportContainer&quot;, scale: 0.5 });</code> |
|---|

You can also change the scale after rendering, in this case to more than double size (250%):

| <code>report .scale(2.5) .run();</code> |
|---|

Alternatively, you can turn off the container resizing and modify the size of the container explicitly:

| <code>var report = v.report({ resource: &quot;/public/Sample&quot;, container: &quot;#reportContainer&quot;, scale: &quot;container&quot;, autoresize: false }); $(&quot;#reportContainer&quot;).width(500).height(500); report.resize();</code> |
|---|

| <code>var report = jrioClient.report({ resource: &quot;/public/Sample&quot;, container: &quot;#reportContainer&quot;, scale: &quot;container&quot;, autoresize: false }); $(&quot;#reportContainer&quot;).width(500).height(500); report.resize();</code> |
|---|

To make the Report Viewer responsive, an additional property is introduced in Visualize.js that is `reportContainerWidth`. You need to set the value of this property to the width of the report container. Then this value is passed to the report execution process as `REPORT_CONTAINER_WIDTH` built-in parameter value.

| <code>visualize({ auth: {... } }, function(v) { let reportConfig = { resource: &quot;/public/ResponsiveReport&quot;, container: &quot;#container&quot;, reportContainerWidth: getContainerWidth(), events: { responsiveBreakpointChanged: function(error) { if (error) { console.log(error); } else { report.destroy(); // rerun report reportConfig.reportContainerWidth = getContainerWidth(); report = v.report(reportConfig); } } }, error: (e) =&gt; console.error(e.message &#124;&#124; e) }; let report = v.report(reportConfig); function getContainerWidth() { return document.getElementById(&quot;container&quot;).clientWidth; } });</code> |
|---|

## Setting Report Pagination

To set or change the pages displayed in the report, update the `pages` object of the report properties and invoke the `run` function again.

| <code>report .pages(5) .run(); // re-render report with page 5 into the same container report .pages(&quot;2&quot;) // string is also allowed .run(); report .pages(&quot;4-6&quot;) // a range of numbers as a string is also possible .run(); report .pages({ // alternative object notation pages: &quot;4-6&quot; }) .run();</code> |
|---|

The `pages` object of the report properties also supports bookmarks by specifying the `anchor` property. You can also specify both pages and bookmarks as shown in the example below. For more information about bookmarks, see [Providing Bookmarks in Reports](javascript-api-usage-interactive-reports.md).

| <code>report .pages({ // bookmark inside report to navigate to anchor: &quot;summary&quot; }) .run(); report .pages({ // set bookmark to scroll report to in scope of provided pages pages: &quot;2-5&quot;, anchor: &quot;summary&quot; }) .run();</code> |
|---|

## Creating Pagination Controls (Next/Previous)

Again, the power of Visualize.js comes from these simple controls that you can access programmatically. You can create any sort of mechanism or user interface to select the page. In this example, the HTML has buttons that allow the user to choose the next or previous pages.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ resource: &quot;/public/Samples/Reports/AllAccounts&quot;, container: &quot;#container&quot; }); $(&quot;#previousPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; report .pages(--currentPage) .run() .fail(function(err) { alert(err); }); }); $(&quot;#nextPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; report .pages(++currentPage) .run() .fail(function(err) { alert(err); }); }); });</code> |
|---|

Again, the power of the JasperReports IO JavaScript API comes from these simple controls that you can access programmatically. You can create any sort of mechanism or user interface to select the page. In this example, the HTML has buttons that allow the user to choose the next or previous pages.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, container: &quot;#reportContainer&quot;, error: function(err) { alert(err); }, }); $(&quot;#previousPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; report .pages(--currentPage) .run() .fail(function(err) { alert(err); }); }); $(&quot;#nextPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; report .pages(++currentPage) .run() .fail(function(err) { alert(err); }); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;previousPage&quot;&gt;Previous Page&lt;/button&gt;&lt;button id=&quot;nextPage&quot;&gt;Next Page&lt;/button&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;previousPage&quot;&gt;Previous Page&lt;/button&gt;&lt;button id=&quot;nextPage&quot;&gt;Next Page&lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Creating Pagination Controls (Range)

JavaScript Example:

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ resource: &quot;/public/Samples/Reports/AllAccounts&quot;, container: &quot;#container&quot; }); $(&quot;#pageRange&quot;).change(function() { report .pages($(this).val()) .run() .fail(function(err) { alert(err); }); }); });</code> |
|---|

JavaScript Example:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, container: &quot;#reportContainer&quot;, error: function(err) { alert(err); }, }); $(&quot;#pageRange&quot;).change(function() { report .pages($(this).val()) .run() .fail(function(err) { alert(err); }); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; Page range: &lt;input type=&quot;text&quot; id=&quot;pageRange&quot;&gt;&lt;/input&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; Page range: &lt;input type=&quot;text&quot; id=&quot;pageRange&quot;&gt;&lt;/input&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Exporting From a Report

To export a report, invoke its `export` function and specify the `outputFormat` property. You MUST wait until the `run` action has completed before starting the export. The following export formats are supported:

`"pdf", "xlsx", "rtf", "csv", "xml", "odt", "ods", "docx", "json", "pptx"`

For CSV and JSON output, see Exporting Data From a Report. Note that the HTML output of a report is not available through Visualize.js.

To export a report, invoke its export function and specify the outputFormat property. You MUST wait until the run action has completed before starting the export. The following export formats are supported:

`"pdf", "docx", "pptx", "csv", "xlsx", "rtf", "odt", "ods", "html", "xml", "data_csv", "data_json," "data_xlsx"`

The last three are for pure data output, also known as "metadata" exporters in the JR Library, and you can learn more about them in Exporting Data From a Report.

| <code>report.run(exportToPdf); function exportToPdf() { report .export({ outputFormat: &quot;pdf&quot; }) .done(function (link) { window.open(link.href); // open new window to download report }) .fail(function (err) { alert(err.message); }); }</code> |
|---|

The following sample exports 10 pages of the report to a paginated Excel spreadsheet:

| <code>report.run(exportToPaginatedExcel); function exportToPaginatedExcel() { report .export({ outputFormat: &quot;xlsx&quot;, pages: &quot;1-10&quot;, ignorePagination: false }) .done(function(link){ window.open(link.href); // open new window to download report }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

The following sample exports the part of report associated with a named anchor:

| <code>report.run(exportPartialPDF); function exportPartialPDF() { report .export({ outputFormat: &quot;pdf&quot;, pages: { anchor: &quot;summary&quot; } }) .done(function(link){ window.open(link.href); //open new window to download report }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

The following example creates a user interface for exporting a report:

| <code>visualize({ auth: { ... } }, function (v) { var $select = buildControl(&quot;Export to: &quot;, v.report.exportFormats), $button = $(&quot;#button&quot;), report = v.report({ resource: &quot;/public/Samples/Reports/5g.AccountsReport&quot;, container: &quot;#container&quot;, success: function () { button.removeAttribute(&quot;disabled&quot;); }, error: function (error) { console.log(error); } }); $button.click(function () { console.log($select.val()); report.export({ //export options here outputFormat: $select.val(), //exports all pages if not specified //pages: &quot;1-2&quot; }, function (link) { var url = link.href ? link.href : link; window.location.href = url; }, function (error) { console.log(error); }); }); function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); var $control = $(content); $control.insertBefore($(&quot;#button&quot;)); //return select return $($control&#91;1&#93;); } });</code> |
|---|

The following example creates a user interface for exporting a report:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var $select = buildControl(&quot;Export to: &quot;, &#91;&quot;pdf&quot;,&quot;xlsx&quot;,&quot;docx&quot;,&quot;pptx&quot;,&quot;csv&quot;,&quot;rtf&quot;,&quot;odt&quot;,&quot;ods&quot;,&quot;html&quot;,&quot;xml&quot;,&quot;data&#95;csv&quot;,&quot;data&#95;json&quot;,&quot;data&#95;xlsx&quot;&#93;), $button = $(&quot;#button&quot;), report = jrioClient.report({ resource: &quot;/samples/reports/OrdersTable&quot;, container: &quot;#reportContainer&quot;, success: function () { button.removeAttribute(&quot;disabled&quot;); }, error: function (error) { console.log(error); } }); $button.click(function () { console.log($select.val()); report.export({ //export options here outputFormat: $select.val(), //exports all pages if not specified //pages: &quot;1-2&quot; }, function (link) { var url = link.href ? link.href : link; window.location.href = url; }, function (error) { console.log(error); }); }); function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); var $control = $(content); $control.insertBefore($(&quot;#button&quot;)); //return select return $($control&#91;1&#93;); } });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;button&quot; disabled&gt;Export&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button id=&quot;button&quot; disabled&gt;Export&lt;/button&gt; &lt;!-- Provide a container for the report --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Exporting Data From a Report

You can also request the raw data of the report in CSV or JSON format.

The following example shows how to export data in CSV format. CSV output is plain text that you must parse to extract the values that you need:

| <code>report.run(exportToCsv); function exportToCsv() { report .export({ outputFormat: &quot;csv&quot; }) .done(function(link, request){ request() .done(function(data) { // use data here, data is CSV format in plain text }); .fail(function(err){ //handle errors here }); }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

You can also request the raw data of the report in CSV, XLSX or JSON format.

The following example shows how to export pure data in CSV format using the metadata CSV exporter. CSV output is plain text that you must parse to extract the values that you need.

| <code>report.run(exportToCsv); function exportToCsv() { report .export({ outputFormat: &quot;data&#95;csv&quot; }) .done(function(link, request){ request() .done(function(data) { // use data here, data is CSV format in plain text }) .fail(function(err){ //handle errors here }); }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

The following example shows how to export data in JSON format. By its nature, JSON format can be used directly as data within your JavaScript.

| <code>report.run(exportToJson); function exportToJson() { report .export({ outputFormat: &quot;json&quot; }) .done(function(link, request){ request({ dataType: &quot;json&quot; }) .done(function(data) { // use JSON data as objects here }) .fail(function(err){ //handle errors here }); }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

The following example shows how to export data in JSON format. By its nature, JSON format can be used directly as data within your JavaScript.

| <code>report.run(exportToJson); function exportToJson() { report .export({ outputFormat: &quot;data&#95;json&quot; }) .done(function(link, request){ request({ dataType: &quot;json&quot; }) .done(function(data) { // use JSON data as objects here }) .fail(function(err){ //handle errors here }); }) .fail(function(err){ alert(err.message); }); }</code> |
|---|

## Refreshing a Report

JavaScript Example:

| <code>visualize({ auth: { ... } }, function (v) { var alwasyRefresh = false; var report = v.report({ //skip report running during initialization runImmediately: !alwasyRefresh, resource: &quot;/public/viz/usersReport&quot;, container: &quot;#container1&quot;, }); if (alwasyRefresh){ report.refresh(); } $(&quot;button&quot;).click(function(){ report .refresh() .done(function(){console.log(&quot;Report Refreshed!&quot;);}) .fail(function(){alert(&quot;Report Refresh Failed!&quot;);}); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;button&gt;Refresh&lt;/button&gt; &lt;div id=&quot;container1&quot;&gt;&lt;/div&gt;</code> |
|---|

JavaScript Example:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var alwaysRefresh = false; var report = jrioClient.report({ //skip report running during initialization runImmediately: !alwaysRefresh, resource: &quot;/samples/reports/FirstJasper&quot;, container: &quot;#reportContainer&quot;, }); if (alwaysRefresh){ report.refresh(); } $(&quot;button&quot;).click(function(){ report .refresh() .done(function(){console.log(&quot;Report Refreshed!&quot;);}) .fail(function(){alert(&quot;Report Refresh Failed!&quot;);}); }); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button&gt;Refresh&lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Canceling Report Execution

To stop a running report, call its `cancel` function:

| <code>... report .cancel() .done(function(){ alert(&quot;Report Canceled&quot;); }) .fail(function(){ alert(&quot;Report Failed&quot;); });</code> |
|---|

The following example is more complete and creates a UI for a spinner and cancel button for a long-running report.

| <code>var spinner = createSpinner(); visualize({ auth: { ... } }, function (v) { var button = $(&quot;button&quot;); var report = v.report({ resource: &quot;/public/Reports/Slow&#95;Report&quot;, container: &quot;#container&quot;, events: { changeTotalPages : function(){ spinner.remove(); } } }); button.click(function () { report .cancel() .then(function () { spinner.remove(); alert(&quot;Report Canceled!&quot;); }) .fail(function () { alert(&quot;Can&#x27;t Cancel Report&quot;); }); }); }); function createSpinner() { var opts = { lines: 17, length: 3, width: 2, radius: 3, corners: 0.6, rotate: 0, direction: 1, color: &#x27;#000&#x27;, speed: 1, trail: 60, shadow: false, hwaccel: false, zIndex: 2e9, top: &#x27;auto&#x27;, left: &#x27;auto&#x27;, className: &#x27;spinner&#x27; }; var container = $(&quot;#spinner&quot;); var spinner = new Spinner(opts).spin(container&#91;0&#93;); return container; }</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://fgnass.github.io/spin.js/spin.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;div id=&quot;spinner&quot;&gt;&lt;/div&gt; &lt;button&gt;Cancel&lt;/button&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The following example is more complete and creates a UI for a cancel button for a long-running report.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var button = $(&quot;button&quot;); var report = jrioClient.report({ resource: &quot;/samples/reports/SlowReport&quot;, container: &quot;#reportContainer&quot;, events: { changeTotalPages : function(){ button.remove(); } } }); button.click(function () { report .cancel() .then(function () { button.remove(); alert(&quot;Report Canceled!&quot;); }) .fail(function () { alert(&quot;Can&#x27;t Cancel Report&quot;); }); }); });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;http://bi.example.com:8080/jriosjapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;button&gt;Cancel&lt;/button&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|

## Discovering Available Charts and Formats

You can write code to discover and display the types of charts and export formats that can be specified. The following example reads the `exportFormats`, `chart.types`, and `table.column.types` of the given report and dynamically creates a selection dialog for each:

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { buildControl(&quot;Report export formats&quot;, v.report.exportFormats); buildControl(&quot;Chart types&quot;, v.report.chart.types); buildControl(&quot;Report table column types&quot;, v.report.table.column.types); }); function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } console.log(options); if (!options.length){ console.log(options); } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); $(&quot;#container&quot;).append($(content)); }</code> |
|---|
