# JavaScript API Usage - Hyperlinks

Both reports and dashboards include hyperlinks (URLs) that link to websites or other reports. The JasperReports IO JavaScript API Visualize.js gives you access to the links so that you can customize them or open them differently. For links generated in the report, you can customize both the appearance and the container where they are displayed.

This chapter contains the following sections:

- Structure of Hyperlinks
- Customizing Links
- Drill-Down in Separate Containers
- Accessing Data in Links

## Structure of Hyperlinks

The following JSON schema describes all the parameters on links, although not all are present in all cases.

| <code>&quot;jrLink&quot;: { &quot;title&quot;: &quot;JR Hyperlink&quot;, &quot;description&quot;: &quot;A JSON Schema describing JR hyperlink&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;:{ &quot;id&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink id, reflected in corresponding attribute in DOM. Is not used for AdHocExecution hyperlink type.&quot; }, &quot;type&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink type. Default types are LocalPage, LocalAnchor, RemotePage, RemoteAnchor, Reference, ReportExecution, AdHocExecution. Custom hyperlink types are possible&quot; }, &quot;target&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink target. Default targets are Self, Blank, Top, Parent. Custom hyperlink targets are possible&quot; }, &quot;tooltip&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink tooltip&quot; }, &quot;href&quot;: { &quot;type&quot; : &quot;string&quot;, &quot;description&quot;: &quot;Hyperlink reference. Is an empty string for LocalPage, LocalAnchor and ReportExecution hyperlink types&quot; }, &quot;parameters&quot;: { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Hyperlink parameters. Any additional parameters for hyperlink&quot; }, &quot;resource&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Repository resource URI of resource mentioned in hyperlink. For LocalPage and LocalAnchor points to current report, for ReportExecution - to &#95;report parameter&quot; }, &quot;pages&quot;: { &quot;type&quot;: &#91;&quot;integer&quot;, &quot;string&quot;&#93;, &quot;description&quot;: &quot;Page to which hyperlink points to. Is actual for LocalPage, RemotePage and ReportExecution hyperlink types&quot; }, &quot;anchor&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Anchor to which hyperlink points to. Is actual for LocalAnchor, RemoteAnchor and ReportExecution hyperlink types&quot; } }, &quot;required&quot;: &#91;&quot;type&quot;, &quot;id&quot;&#93; }</code> |
|---|

## Customizing Links

You can customize the appearance of link elements in a generated report in two ways:

- The `linkOptions` exposes the `beforeRender` event to which you can add a listener with access to the links in the document as element pairs.
- The normal click event lets you add a listener that can access to a link when it's clicked.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } },function (v) { v(&quot;#container1&quot;).report({ resource: &quot;/AdditionalResourcesForTesting/Drill&#95;Reports&#95;with&#95;Controls/main&#95;report&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(function (pair) { var el = pair.element; el.style.backgroundColor = &quot;red&quot;; }); }, events: { &quot;click&quot;: function(ev, link){ if (confirm(&quot;Change color of link id &quot; + link.id + &quot; to green?&quot;)){ ev.currentTarget.style.backgroundColor = &quot;green&quot;; ev.target.style.color = &quot;#FF0&quot;;</code> |
|---|
| <code>} } } }, error: function (err) { alert(err.message); } }); });</code> |

You can customize the appearance of link elements in a generated report in two ways:

- The `linkOptions` exposes the `beforeRender` event to which you can add a listener with access to the links in the document as element pairs.
- The normal click event lets you add a listener that can access to a link when it's clicked.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { jrioClient(&quot;#reportContainer&quot;).report({ resource: &quot;/samples/reports/TableReport&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(function (pair) { var el = pair.element; el.style.backgroundColor = &quot;red&quot;; }); }, events: { &quot;click&quot;: function(ev, link){ if (confirm(&quot;Change color of link id &quot; + link.id + &quot; to green?&quot;)){ ev.currentTarget.style.backgroundColor = &quot;green&quot;; ev.target.style.color = &quot;#FF0&quot;; } } } }, error: function (err) { alert(err.message); } }); });</code> |
|---|

## Drill-Down in Separate Containers

By using the method of listing for clicks on hyperlinks, you can write a JasperReports IO JavaScript API script that sets the destination of drill-down report links to another container. This way, you can create display layouts or overlays for viewing drill-down links embedded in your reports. This sample code also changes the cursor for the embedded links, so they are more visible to users.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { jrioClient(&quot;#main&quot;).report({ resource: &quot;/samples/reports/TableReport&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(showCursor); }, events: { &quot;click&quot;: function(ev, link){ if (link.type == &quot;ReportExecution&quot;){ jrioClient(&quot;#drill-down&quot;).report({ resource: link.parameters.&#95;report, params: { latitude: &#91;link.parameters.latitude&#93;, longitude: &#91;link.parameters.longitude&#93;, zoom: &#91;link.parameters.zoom&#93; }, }); } console.log(link); } } }, error: function (err) { alert(err.message); } }); function showCursor(pair){ var el = pair.element; el.style.cursor = &quot;pointer&quot;; } });</code> |
|---|

By using the method of listing for clicks on hyperlinks, you can write a visualize.js script that sets the destination of drill-down report links to another container. This way, you can create display layouts or overlays for viewing drill-down links embedded in your reports. This sample code also changes the cursor for the embedded links, so they are more visible to users.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { v(&quot;#main&quot;).report({ resource: &quot;/MyReports/Drill&#95;Reports&#95;with&#95;Controls/main&#95;report&quot;, linkOptions: { beforeRender: function (linkToElemPairs) { linkToElemPairs.forEach(showCursor); }, events: { &quot;click&quot;: function(ev, link){ if (link.type == &quot;ReportExecution&quot;){ v(&quot;#drill-down&quot;).report({ resource: link.parameters.&#95;report, params: { city: &#91;link.parameters.city&#93;, country: link.parameters.country, state: link.parameters.state }, }); } console.log(link); } } }, error: function (err) { alert(err.message); } });</code> |
|---|
| <code>function showCursor(pair){ var el = pair.element; if (typeof(el) != &quot;undefined&quot;) { el.style.cursor = &quot;pointer&quot;; } } });</code> |

Associated HTML:

| <code>&lt;script src=&quot;http://underscorejs.org/underscore.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide a container for the main report and one for the drill-down --&gt; &lt;div&gt; &lt;div style=&quot;width:830px;&quot; id=&quot;main&quot;&gt;&lt;/div&gt; &lt;div style=&quot;width:500px;&quot; id=&quot;drill-down&quot;&gt;&lt;/div&gt; &lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;http://underscorejs.org/underscore.js&quot;&gt;&lt;/script&gt; &lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide a container for the main report and one for the drill-down --&gt; &lt;div&gt; &lt;div id=&quot;main&quot;&gt;&lt;/div&gt; &lt;div id=&quot;drill-down&quot;&gt;&lt;/div&gt; &lt;/div&gt;</code> |
|---|

Associated CSS:

| <code>#main{ float: left; } #drill-down{ float: left; }</code> |
|---|

## Accessing Data in Links

In this example, we access the hyperlinks through the `data.links` structure after the report has successfully rendered. From this structure, we can read the tooltips that were set in the JRXML of the report. The script uses the information in the tooltips of all links in the report to create a drop-down selector of city name options.

By using link tooltips, your JRXML can create reports that pass runtime information to the display logic in your JavaScripts.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { var $select = $(&quot;#selectCity&quot;), report = v.report({ resource: &quot;/MyReports/Drill&#95;Reports&#95;with&#95;Controls/main&#95;report&quot;, container: &quot;#main&quot;, success: refreshSelect, error: showError });</code> |
|---|
| <code>function refreshSelect(data){ console.log(data); var options = data.links.reduce(function(memo, link){ console.log(link); return memo + &quot;&quot;+link.tooltip+&quot;&quot;; },&quot;&quot;); $select.html(options); } $(&quot;#previousPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; goToPage(--currentPage); }); $(&quot;#nextPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; goToPage(++currentPage); }); function goToPage(numder){ report .pages(numder) .run() .done(refreshSelect) .fail(showError); } function showError(err){ alert(err.message); } });</code> |

By using link tooltips, your JRXML can create reports that pass runtime information to the display logic in your JavaScripts.

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var $select = $(&quot;#selectCity&quot;), report = jrioClient.report({ resource: &quot;/samples/reports/TableReport&quot;, container: &quot;#main&quot;, success: refreshSelect, error: showError }); function refreshSelect(data){ console.log(data); $.each(data.links, function (i, item) { $select.append($(&#x27;&lt;option&gt;&#x27;, { value: item.id, text : item.tooltip })); }); }</code><br><code>$(&quot;#previousPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; goToPage(--currentPage); }); $(&quot;#nextPage&quot;).click(function() { var currentPage = report.pages() &#124;&#124; 1; goToPage(++currentPage); }); function goToPage(numder){ report .pages(numder) .run() .done(refreshSelect) .fail(showError); } function showError(err){ alert(err.message); } });</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to visualize.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jasperserver-pro/client/visualize.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selectCity&quot;&gt;&lt;/select&gt; &lt;button id=&quot;previousPage&quot;&gt;Previous Page&lt;/button&gt; &lt;button id=&quot;nextPage&quot;&gt;Next Page&lt;/button&gt; &lt;!-- Provide a container for the main report --&gt; &lt;div&gt; &lt;div style=&quot;width:20px;&quot;&gt;&lt;/div&gt; &lt;div style=&quot;width:500px;&quot; id=&quot;main&quot;&gt;&lt;/div&gt; &lt;/div&gt;</code> |
|---|

Associated HTML:

| <code>&lt;script src=&quot;https://code.jquery.com/jquery-3.3.1.min.js&quot;&gt;&lt;/script&gt; &lt;!-- Provide the URL to jrio.js --&gt; &lt;script src=&quot;http://bi.example.com:8080/jriojsapi/client/jrio.js&quot;&gt;&lt;/script&gt; &lt;select id=&quot;selectCity&quot;&gt;&lt;/select&gt; &lt;button id=&quot;previousPage&quot;&gt;Previous Page&lt;/button&gt; &lt;button id=&quot;nextPage&quot;&gt;Next Page&lt;/button&gt; &lt;!-- Provide a container for the main report --&gt; &lt;div&gt; &lt;div &gt;&lt;/div&gt; &lt;div id=&quot;main&quot;&gt;&lt;/div&gt; &lt;/div&gt;</code> |
|---|

Associated CSS:

| <code>#main{ float: left; }</code> |
|---|
