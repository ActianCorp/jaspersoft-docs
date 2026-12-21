# JavaScript API Usage - Report Events

Depending on the size of your data, the `report` function can run for several seconds or minutes, just like reports in the JasperReports Server UI. You can listen for events that give the status of running reports and display pages sooner.

This chapter contains the following sections:

- Tracking Completion Status
- Tracking Report Container Size
- Listening for Page Totals
- Listening for the Last Page
- Customizing a Report's DOM Before Rendering

## Tracking Completion Status

By listening for the `reportCompleted` event, you can give information or take action when a report finishes rendering.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ // run example with a very long report resource: &quot;/public/Samples/Reports/RevenueDetailReport&quot;, container: &quot;#container&quot;, events: { reportCompleted: function(status) { alert(&quot;Report status: &quot;+ status+ &quot;!&quot;); } }, error: function(error) { alert(error); }, }); });</code> |
|---|

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ // run example with a very long report resource: &quot;/samples/reports/SlowReport&quot;, container: &quot;#reportContainer&quot;, events: { reportCompleted: function(status) { alert(&quot;Report status: &quot;+ status + &quot;!&quot;); } }, error: function(error) { alert(error); }, }); });</code> |
|---|

## Tracking Report Container Size

By listening for the `responsiveBreakpointChanged` event, you can track when the container size has been passed from one interval to another.

| <code>visualize({ auth: {... } }, function(v) { let reportConfig = { resource: &quot;/public/ResponsiveReport&quot;, container: &quot;#container&quot;, reportContainerWidth: getContainerWidth(), events: { responsiveBreakpointChanged: function(error) { if (error) { console.log(error); } else { report.destroy(); // rerun report reportConfig.reportContainerWidth = getContainerWidth(); report = v.report(reportConfig); } } }, error: (e) =&gt; console.error(e.message &#124;&#124; e) }; let report = v.report(reportConfig); function getContainerWidth() { return document.getElementById(&quot;container&quot;).clientWidth; } });</code> |
|---|

## Listening for Page Totals

By listening for the `changeTotalPages` event, you can track the filling of the report.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ resource: &quot;/public/Samples/Reports/AllAccounts&quot;, container: &quot;#container&quot;, error: function(error) { alert(error); }, events: { changeTotalPages: function(totalPages) { alert(&quot;Total Pages:&quot; + totalPages); } } }); });</code> |
|---|

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ // run example with a very long report resource: &quot;/samples/reports/SlowReport&quot;, container: &quot;#reportContainer&quot;, events: { changeTotalPages: function(totalPages) { alert(&quot;Total Pages:&quot; + totalPages); } }, error: function(error) { alert(error); }, }); });</code> |
|---|

## Listening for the Last Page

Listening for the `pageFinal` event, lets you know when the last page of a running report has been generated.

| <code>visualize({ auth: { ... } }, function (v) { var report = v.report({ // run example with a very long report resource: &quot;/public/Samples/Reports/RevenueDetailReport&quot;, container: &quot;#container&quot;, events: { pageFinal: function(el) { console.log(el); alert(&quot;Final page is rendered!&quot;); }, reportCompleted: function(status) { alert(&quot;Report status: &quot;+ status+ &quot;!&quot;); } }, error: function(error) { alert(error); }, }); });</code> |
|---|

## Customizing a Report's DOM Before Rendering

By listening for the `beforeRender` event, you can access the Document Object Model (DOM) of the report to view or modify it before it is displayed. In the example the listener finds `span` elements and adds a color style and an attribute `my-attr="test"` to each one.

| <code>visualize({ auth: { ... } }, function (v) { // enable report chooser $(&#x27;:disabled&#x27;).prop(&#x27;disabled&#x27;, false); //render report from provided resource startReport(); $(&quot;#selected&#95;resource&quot;).change(startReport); function startReport () { // clean container $(&quot;#container&quot;).html(&quot;&quot;); // render report from another resource v(&quot;#container&quot;).report({ resource: $(&quot;#selected&#95;resource&quot;).val(), events:{ beforeRender: function(el){ // find all spans $(el).find(&quot;.jrPage td span&quot;) .each(function(i, e){ // make them red $(e).css(&quot;color&quot;,&quot;red&quot;) .attr(&quot;data-my-attr&quot;, &quot;test&quot;); }); console.log($(el).find(&quot;.jrPage&quot;).html()); } } }); }; });</code> |
|---|

By listening for the `beforeRender` event, you can access the Document Object Model (DOM) of the report to view or modify it before it is displayed. In the example the listener finds `span` elements and adds a color style and an attribute `my-attr="test"` to each one.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { // enable report chooser $(&#x27;:disabled&#x27;).prop(&#x27;disabled&#x27;, false); //render report from provided resource startReport(); $(&quot;#selected&#95;resource&quot;).change(startReport); function startReport () { // clean container $(&quot;#reportContainer&quot;).html(&quot;&quot;); // render report from another resource jrioClient(&quot;#reportContainer&quot;).report({ resource: $(&quot;#selected&#95;resource&quot;).val(), events:{ beforeRender: function(el){ // find all spans $(el).find(&quot;.jrPage td.jrcolHeader span&quot;) .each(function(i, e){ // make them red $(e).css(&quot;color&quot;,&quot;red&quot;) .attr(&quot;data-my-attr&quot;, &quot;test&quot;); }); console.log($(el).find(&quot;.jrPage&quot;).html()); } } }); }; });;</code> |
|---|

The HTML page that displays the report uses a static list of reports in a drop-down selector, but otherwise needs only a container element. This is similar to the basic report example in [Rendering a Report](javascript-api-reference-report.md), except that the JavaScript above will change the report before it's displayed.

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selected&#95;resource&quot; disabled=&quot;true&quot; name=&quot;report&quot;&gt; &lt;option value=&quot;/public/Samples/Reports/1.&#95;Geographic&#95;Results&#95;by&#95;Segment&#95;Report&quot;&gt;Geographic Results by Segment&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/2&#95;Sales&#95;Mix&#95;by&#95;Demographic&#95;Report&quot;&gt;Sales Mix by Demographic&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/3&#95;Store&#95;Segment&#95;Performance&#95;Report&quot;&gt;Store Segment Performance&lt;/option&gt; &lt;option value=&quot;/public/Samples/Reports/04.&#95;Product&#95;Results&#95;by&#95;Store&#95;Type&#95;Report&quot;&gt;Product Results by Store Type&lt;/option&gt; &lt;/select&gt; &lt;!-- Provide a container to render your visualization --&gt; &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;</code> |
|---|

The HTML page that displays the report uses a static list of reports in a drop-down selector, but otherwise needs only a container element. This is similar to the basic report example in [Rendering a Report](javascript-api-reference-report.md), except that the JavaScript above will change the report before it's displayed.

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selected&#95;resource&quot; disabled=&quot;true&quot; name=&quot;report&quot;&gt; &lt;option value=&quot;/samples/reports/TableReport&quot;&gt;Table Report&lt;/option&gt; &lt;option value=&quot;/samples/reports/OrdersTable&quot;&gt;Orders Table&lt;/option&gt; &lt;/select&gt; &lt;!-- Provide a container to render your visualization --&gt; &lt;div id=&quot;reportContainer&quot;&gt;&lt;/div&gt;</code> |
|---|
