# JavaScript API Reference - Errors

This chapter describes common errors and explains how to handle them with Visualize.js.

This chapter describes common errors and explains how to handle them with the JasperReports IO Javascript API.

This chapter contains the following sections:

- Error Properties
- Common Errors
- Catching Initialization and Authentication Errors
- Catching Search Errors
- Validating Search Properties
- Catching Report Errors
- Catching Input Control Errors
- Validating Input Controls

## Error Properties

The properties structure for `Generic Errors` is defined as follows:

| <code>{ &quot;title&quot;: &quot;Generic Errors&quot;, &quot;description&quot;: &quot;A JSON Schema describing Visualize Generic Errors&quot;, &quot;$schema&quot;: &quot;http://json-schema.org/draft-04/schema#&quot;, &quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: { &quot;errorCode&quot;: { &quot;type&quot;: &quot;string&quot; }, &quot;message&quot;: { &quot;type&quot;: &quot;string&quot; }, &quot;parameters&quot;:{ &quot;type&quot;: &quot;array&quot; } }, &quot;required&quot;: &#91;&quot;errorCode&quot;, &quot;message&quot;&#93; }</code> |
|---|

## Common Errors

The following table lists common errors, their messages, and causes.

| Error | *Message* - Description |
|---|---|
| Page or app not responding | *{no_message}* - If your page or web application has stopped working without notification or errors, check that the server providing visualize.js JasperReports IO JavaScript API is accessible and returning scripts. |
| <code>unexpected.error</code> | *An unexpected error has occurred* - In most of cases this is either a JavaScript exception or an HTTP 500 (Internal Server Error) response from server. |
| <code>schema.validation.error</code> | *JSON schema validation failed: {error_message}* - Validation against schema has failed. Check the <code>validationError</code> property in object for more details. |
| <code>unsupported.</code> <br><code>configuration.error</code> | *{unspecified_message}* - This error happens only when <code>isolateDom = true</code> and <code>defaultJiveUi.enabled = true</code>. These properties are mutually exclusive. |
| <code>authentication.error</code> | *Authentication error* - Credentials are not valid or session has expired. |
| <code>container.not.found.error</code> | *Container was not found in DOM* - The specified container was not found in the DOM:error. |
| <code>report.execution.failed</code> | *Report execution failed* - The report failed to run on the server. |
| <code>report.execution.cancelled</code> | *Report execution was canceled* - Report execution was canceled. |
| <code>report.export.failed</code> | *Report export failed* - The report failed to export on the server. |
| <code>licence.not.found</code> | *JRS missing appropriate license*  *JRIO missing appropriate license*- The server's license was not found. |
| <code>licence.expired</code> | *JRS missing appropriate license*  *JRIO missing appropriate license* - The server's license has expired. |
| <code>resource.not.found</code> | *Resource not found in Repository* - Either the resource doesn't exist in the repository or the user doesn't have permissions to read it. |
| <code>export.pages.out.range</code> | *Requested pages {0} out of range* - The user requested pages that don't exist in the current export. |
| <code>input.controls.</code> <br><code>validation.error</code> | *{server_error_message}* - The wrong input control params were sent to the server. |

## Catching Initialization and Authentication Errors

Visualize.js is designed to have many places where you can catch and handle errors. The visualize function definition, as shown in [Contents of the Visualize.js Script](api-reference-visualize-js.md), is:

| <code>function visualize(properties, callback, errorback, always){}</code> |
|---|

During initialization and authentication, you can handle errors in the third parameter named `errorback` (an error callback). Your application would then have this structure:

| <code>visualize({ auth : { ... } }, function(){ // your application logic }, function(err){ // handle all initialization and authentication errors here })</code> |
|---|

## Catching Search Errors

One way to handle search errors is to specify an error handler as the second parameter of `run`:

| <code>new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false })).run( usefulFunction, function(error){ alert(error); }))</code> |
|---|

Another way to handle search errors is to specify a function as the third parameter of `run`. This function is an `always` handler that runs every time when operation ends.

| <code>new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false })).run(usefulFunction, errorHandler, function(resultOrError){ alert(resultOrError); }))</code> |
|---|

## Validating Search Properties

You can also validate the structure of the search properties without making an actual call to the search function:

| <code>var call = new ResourcesSearch({ server:&quot;http://localhost:8080/jasperserver-pro&quot;, folderUri: &quot;/public&quot;, recursive: false })); var error = call.validate(); if (!error){ // valid } else { // invalid, read details from error }</code> |
|---|

## Catching Report Errors

To catch and handle errors when running reports, define the contents of the `err` function as shown in the following sample:

| <code>visualize({ auth : { ... } }, function(v){ var report = v.report({ error: function(err){ // invoked once report is initialized and has run } }); report .run() .fail(function(err){ // handle errors here }); )</code> |
|---|

To catch and handle errors when running reports, define the contents of the `err` function as shown in the following sample:

| <code>jrio.config({ ... }); jrio(function(jrioClient) { var report = jrioClient.report({ error: function(err){ // invoked once report is initialized and has run } }); report .run() .fail(function(err){ // handle errors here }); )</code> |
|---|

## Catching Input Control Errors

Catching and handling input control errors is very similar to handling report errors. Define the contents of the `err` function that gets invoked in error conditions, as shown in the following sample:

| <code>visualize({ auth : { ... } }, function(v){ var ic = v.inputControls({ error: function(err){ // invoked once input control is initialized } }); inputControls .run() .fail(function(err){ // handle errors here }); )</code> |
|---|

## Validating Input Controls

You can also validate the structure of your input controls without making an actual call. However, the values of the input controls and their relevance to the named resource are not checked.

| <code>var ic = new InputControls({ server: &quot;http://localhost:8080/jasperserver-pro&quot;, resource: &quot;/public/my&#95;report&quot;, params: { &quot;Country&#95;multi&#95;select&quot;:&#91;&quot;Mexico&quot;&#93;, &quot;Cascading&#95;state&#95;multi&#95;select&quot;:&#91;&quot;Guerrero&quot;, &quot;Sinaloa&quot;&#93; } }); var error = ic.validate(); if (!error){ // valid } else { // invalid, read details from error }</code> |
|---|
