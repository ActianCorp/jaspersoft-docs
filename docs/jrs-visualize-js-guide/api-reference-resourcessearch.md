# API Reference - resourcesSearch

The `resourcesSearch` function performs searches in the repository to find content that can be displayed by visualize.js.

This chapter contains the following sections:

- Search Properties
- Search Functions
- Finding Resources
- Reusing a Search Instance
- Reusing Search Results
- Discovering Available Types

## Search Properties

The properties structure passed to the `resourcesSearch` function is defined as follows:

| <code>{ &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;server&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Url to JRS instance.&quot; }, &quot;q&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Query string. Search for occurrence in label or description of resource.&quot; }, &quot;folderUri&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Parent folder URI.&quot;, &quot;pattern&quot;: &quot;^/&#92;&#92;w&#42;(/&#92;&#92;w+)&#42;$&quot; },</code> |
|---|
| <code>&quot;types&quot;: { &quot;type&quot;: &quot;array&quot;, &quot;description&quot;: &quot;Type of resources to search.&quot;, &quot;items&quot;: { &quot;type&quot;:&quot;string&quot;, &quot;enum&quot;: &#91; &quot;folder&quot;, &quot;dataType&quot;, &quot;jdbcDataSource&quot;, &quot;awsDataSource&quot;, &quot;jndiJdbcDataSource&quot;, &quot;virtualDataSource&quot;, &quot;customDataSource&quot;, &quot;beanDataSource&quot;, &quot;xmlaConnection&quot;, &quot;listOfValues&quot;, &quot;file&quot;, &quot;reportOptions&quot;, &quot;dashboard&quot;, &quot;adhocDataView&quot;, &quot;query&quot;, &quot;olapUnit&quot;, &quot;reportUnit&quot;, &quot;domainTopic&quot;, &quot;semanticLayerDataSource&quot;, &quot;secureMondrianConnection&quot;, &quot;mondrianXmlaDefinition&quot;, &quot;mondrianConnection&quot;, &quot;inputControl&quot; &#93; } }, &quot;offset&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;description&quot;: &quot;Pagination. Index of first resource to show.&quot;, &quot;minimum&quot;: 0 }, &quot;limit&quot;: { &quot;type&quot;: &quot;integer&quot;, &quot;description&quot;: &quot;Pagination. Resources count per page.&quot;, &quot;minimum&quot;: 0 }, &quot;recursive&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Flag indicates if search should be recursive.&quot; },</code> |
| <code>&quot;sortBy&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Field to sort on.&quot;, &quot;enum&quot;: &#91; &quot;uri&quot;, &quot;label&quot;, &quot;description&quot;, &quot;type&quot;, &quot;creationDate&quot;, &quot;updateDate&quot;, &quot;accessTime&quot;, &quot;popularity&quot; &#93; }, &quot;accessType&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Filtering by type of access, e.g. what was done with resource.&quot;, &quot;enum&quot;: &#91; &quot;viewed&quot;, &quot;modified&quot; &#93; }, &quot;showHiddenItems&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Flag indicates if hidden items should present in results.&quot; }, &quot;forceTotalCount&quot;: { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;If true, Total-Count header is always set (impact on performance), otherwise - in first page only&quot; } }, &quot;required&quot;: &#91;&quot;server&quot;&#93; }</code> |

## Search Functions

The `resourcesSearch` function exposes the following functions:

| <code>define(function () { /&#42;&#42; &#42; Constructor. Takes context as argument. &#42; @param contextObj - map of properties. &#42;/ function ResourcesSearch(contextObj){}; /&#42;&#42; &#42; Get/Set &#x27;q&#x27; parameter of the query &#42; @param contextObj - map of properties. &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.q= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;folderUri&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.folderUri= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;type&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.type= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;offset&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.offset= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;limit&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.limit= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;recursive&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.recursive= function(value){};</code> |
|---|
| <code>/&#42;&#42; &#42; Get/Set &#x27;sortBy&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.sortBy= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;accessType&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.accessType= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;showHiddenItems&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.showHiddenItems= function(value){}; /&#42;&#42; &#42; Get/Set &#x27;forceTotalCount&#x27; parameter of the query &#42; @param value - new value, optional &#42; @returns this if &#x27;value&#x27; sent to the method, &#42; otherwise returns current value of the parameter &#42;/ ResourcesSearch.prototype.forceTotalCount= function(value){}; return ResourcesSearch; });</code> |

## Finding Resources

The following code example shows how to perform a search and store the results in a variable:

| <code>// Populate the repository list JRSClient.resourcesSearch({ // server: serverUrl, folderUri:&quot;/public/Samples&quot;, recursive:true, types:&#91;&quot;reportUnit&quot;, &quot;dashboard&quot;&#93;, success:listRepository, error:function (err) { alert(err); } });</code> |
|---|

The next two examples show different ways of handling results after making a simple repository search in the Public folder.

| <code>new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false })).run(function(resourceLookups){ // results here });</code> |
|---|

| <code>var search = v.resourcesSearch({ folderUri: &quot;/public&quot;, recursive: false, success: function(repo) { console.log(repo.data()); // resourceLookups } });</code> |
|---|

You can also specify the `runImmediately:false` parameter so that you can set up the search in the first call, and run it later in a separate call. In the following code sample, the first statement builds a query but makes no request to the server, and the second statement actually sends the request, which executes the query.

| <code>var query = v.resourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false, runImmediately : false })); query.run().done(function(results){ })</code> |
|---|

## Reusing a Search Instance

If you make multiple searches, for example in different folders, you can create a function to do that using the `ResourcesSearch` function.

| <code>var folderContentQuery = new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, recursive: false })); // call 1 folderContentQuery.folderUri(&quot;/uri1&quot;).run(doSomethingWithResultFunction); ... // call 2 after some time folderContentQuery.folderUri(&quot;/uri2&quot;).run(doSomethingWithResultFunction);</code> |
|---|

## Reusing Search Results

Code example:

| <code>var call = new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false })).run(function(resourceLookups){ // data() available here }); // at this point call.data() will return null until the run callback is called. call.data() === null // -&gt; true ..... // if some data was obtained earlier, it accessible via data() var resourceLookups = call.data();</code> |
|---|

## Discovering Available Types

You can write code to discover and display the types that can be searched and types of sorting that can be specified.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization: &quot;organization&#95;1&quot; } }, function (v) { buildControl(&quot;Resources types&quot;, v.resourcesSearch.types); buildControl(&quot;Resources search sort types&quot;, v.resourcesSearch.sortBy); });</code> |
|---|
| <code>function buildControl(name, options) { function buildOptions(options) { var template = &quot;&lt;option&gt;{value}&lt;/option&gt;&quot;; return options.reduce(function (memo, option) { return memo + template.replace(&quot;{value}&quot;, option); }, &quot;&quot;) } console.log(options); if (!options.length){ console.log(options); } var template = &quot;&lt;label&gt;{label}&lt;/label&gt;&lt;select&gt;{options}&lt;/select&gt;&lt;br&gt;&quot;, content = template.replace(&quot;{label}&quot;, name) .replace(&quot;{options}&quot;, buildOptions(options)); $(&quot;#container&quot;).append($(content)); }</code> |
