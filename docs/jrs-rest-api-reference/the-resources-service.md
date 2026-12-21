# The resources Service

The `rest_v2/resources` service searches the repository and accesses the resources it contains. This service provides performance and consistent handling of resource descriptors for all repository resource types. The service has two formats. One format takes search parameters to find resources, and the other format takes a repository URI to access resource descriptors and file contents.

For further information, see:

- [Working With Resources](working-with-resources.md) for general guidelines about using descriptors.
- [Resource Descriptors](resource-descriptors.md) for a reference to every type of resource and its attributes.
- [Working With File Resources](working-with-file-resources.md) to download and upload file resources.
- [Working With Domains](working-with-domains.md) to view domains and their nested resources.

This chapter includes the following sections:

- Searching the Repository
- Paginating Search Results
- Viewing Resource Details
- Creating a Resource
- Modifying a Resource
- Copying a Resource
- Moving a Resource
- Deleting Resources

## Searching the Repository

The resources service, when used without specifying any repository URI, is used to search the repository. The various parameters listed in the following table let you refine the search and specify how you receive search results. For example, the search and results pagination parameters can be used to implement an interface to repository resources in a REST client application.

| Method | URL |   |
|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources?&lt;arguments&gt;</code> |   |
| Argument | Type/Value | Description |
| <code>q</code> | String | Search for resources having the specified text in the name or description. Note that the search string does not match in the ID of resources. |
| <code>folderUri</code> | String | The path of the base folder for the search. |
| <code>recursive</code> | true\|false | Indicates whether the search should include all subfolders recursively. When omitted, the default behavior is recursive (true). |
| <code>excludeFolder</code> | String | A folder to exclude from the results, for example excludeFolder=/public. |
| <code>type</code> | String | Match only resources of the given type. Valid types are listed in [Resource Descriptors](resource-descriptors.md), for example: <code>dataType</code>, <code>jdbcDataSource</code>, <code>reportUnit</code>, or <code>file</code>. Multiple type parameters are allowed. Wrong values are ignored. |
| <code>accessType</code> | viewed<br>\|modified | Filters the results by access events: <code>viewed</code> (by current user) or <code>modified</code> (by current user). By default, no access event filter is applied. |
| <code>dependsOn</code> | <code>/path/to/resource</code> | Searches for all resources depending on the specified resource. Only data source and <code>reportUnit</code> resources may be specified. If this parameter is specified, then all the other parameters except pagination are ignored. |
| <code>showHiddenItems</code> | true\|false | When set to true, the results include nested local resources (in <code>&#95;files</code>) as if they were in the repository. For more information, see [Local Resources](working-with-resources.md). By default, hidden items are not shown (false). |
| <code>favorites</code> | true\|false | When it is set to true, the service lists the resources that are added to Favorites. By default favorites is false. |
| <code>sortBy</code> | optional<br>String | One of the following strings representing a field in the results to sort by: <code>uri</code>, <code>label</code>, <code>description</code>, <code>type</code>, <code>creationDate</code>, <code>updateDate</code>, <code>accessTime</code>, or <code>popularity</code> (based on access events). By default, results are sorted alphabetically by label. |
| <code>limit</code> <br><code>offset</code> <br><code>forceFullPage</code> <br><code>forceTotalCount</code> |   | Pagination is enabled by default, and the default limit is 100 results. By default, permissions are applied after raw results, such that the search returns fewer than 100 items but there are more pages of results. If you work with large repositories, you must handle pagination issues. These parameters are described in Paginating Search Results. |
| Options |   |   |
| <code>accept: application/json</code> (default)<br><code>accept: application/xml</code> |   |   |
| Return Value on Success |   |   |
| 200 OK - The body contains a list of <code>resourceLookup</code> descriptors representing the results of the search. |   |   |

The response of a search is a set of shortened descriptors showing only the common attributes of each resource. One additional attribute specifies the type of the resource. This allows the client to receive a list of resources for display or further processing quickly.

| <code>application/json</code> | <code>application/xml</code> |
|---|---|
| <code>&#91; { &quot;uri&quot; :&quot;/sample/resource/uri&quot;, &quot;label&quot;:&quot;Sample Label&quot;, &quot;description&quot;: &quot;Sample Description&quot;, &quot;type&quot;:&quot;folder&quot; &quot;permissionMask&quot;:&quot;0&quot;, &quot;creationDate&quot;: &quot;2013-07-04T12:18:47&quot;, &quot;updateDate&quot;: &quot;2013-07-04T12:18:47&quot;, &quot;version&quot;:&quot;0&quot; }, ... &#93;</code> | <code>&lt;resources&gt; &lt;resourceLookup&gt; &lt;uri&gt;/sample/resource/uri&lt;/uri&gt; &lt;label&gt;Sample Label&lt;/label&gt; &lt;description&gt;Sample Description &lt;/description&gt; &lt;type&gt;folder&lt;/type&gt; &lt;permissionMask&gt;0&lt;/permissionMask&gt; &lt;creationDate&gt;2013-07-04T12:18:47 &lt;/creationDate&gt; &lt;updateDate&gt;2013-07-04T12:18:47 &lt;/updateDate&gt; &lt;version&gt;0&lt;/version&gt; &lt;/resourceLookup&gt; ... &lt;/resources&gt;</code> |

## Paginating Search Results

Paginating search results can speed up the user experience by making smaller queries and displaying the fewer results one page at a time. By default, a page is approximately 100 repository items. If and when users request another page, your application needs to send another request to the server with the same search parameters but an updated offset number that fetches the next page.

| !!! note<br>    ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    When any folder in your repository contains more than 100 subfolders and resources, then the search results are paginated by default. This means you will not receive all results in a single request. In this case, you must use the pagination parameters to obtain more pages or change the pagination strategy as explained below. |
|---|---|

Your application could perform further optimizations such as requesting a page and storing it before the user requests it. That way, the results can be displayed immediately, and each page can be fetched in the background while the user is looking at the previous page.

Pagination is complicated by the fact that JasperReports Server enforces permissions after performing the query based on your search parameters. This means that a default search can return fewer results than a full page, but this behavior can be configured.

There are 3 different combinations of settings that you can use for pagination.

- Default pagination - Every page may have less than a complete page of results, but this is the fastest strategy and the easiest to implement.
- Full page pagination - Ensures that every page has exactly the number of results that you specify, but this makes the server perform more queries, and it requires extra logic in the client.
- No pagination - Requests all search results in a single reply, which is the simplest to process but can block the caller for a noticeable delay when there are many results.

The advantages and disadvantages of each pagination strategy are described in the following sections. Choose a strategy for your repository searches based on the types of searches being performed, the user performing the search, and the contents of your repository. Every request to the resources service can use a different pagination strategy. It is up to your client app to use the appropriate strategy and process the results accordingly.

### Default Pagination

With the default pagination, every page of results returned by the server may contain less than the designated page size. You can determine the number of actual results from the HTTP headers of the response. The headers also indicate whether there are further pages to fetch.

Default pagination has the best performance and, when configured with the right limit for the size of your repository, almost no delay in response for your users. Because results are filtered by permissions, the user credentials that you specify for the request determine how full each page is:

- The system admin (`superuser`) has access to every resource, and therefore the results are effectively unfiltered and each page is full. But the same can be true when you perform a search as jasperadmin within his organization, or even as a plain user within a folder where the user has full read permission. In these cases, the default pagination is very efficient and has no partially full pages.
- If you are performing a sparse search, for example finding all reports that a given user has permission to access within an entire and large organization, then the results may have many partially full pages, all of differing lengths. In this case, you may prefer to use Full Page Pagination.

| Arguments to resources for Default Pagination |   |   |
|---|---|---|
| Argument | Type/Value | Description |
| <code>limit</code> <br> | integer<br>default is 100 | This defines the page size, which is the maximum number of resources to return in each response. However, with default pagination, the response likely had less than this value of responses. The default limit is 100. You can set the limit higher or lower if you want to process generally larger or smaller pages, respectively. |
| <code>offset</code> | integer | By setting the offset to a whole multiple of the limit, you select a specific page of the results. The default offset is 0 (first page). With a limit of 100, subsequent calls should set <code>offset=100</code> (second page), <code>offset=200</code> (third page), etc. |
| <code>forceFullPage</code> | false (default) | The default is false, so you do not need to specify this parameter. |
| <code>forceTotalCount</code> | true\|false | When true, the <code>Total-Count</code> header is set in every paginated response, which impacts performance. When false, the default, the header is set in the first page only. Note that <code>Total-Count</code> is the intermediate, unfiltered count of results, not the number of results returned by this service. |

With each response, you can process the HTTP headers to help you display the pagination controls:

| Headers in Responses for Default Pagination |   |
|---|---|
| Header | Description |
| <code>Result-Count</code> | This is the number of results that are contained in the current response. It can be less than or equal to the limit. |
| <code>Start-Index</code> | The <code>Start-Index</code> in the response is equal to the offset specified in the request. With a <code>limit=100</code>, it is 0 on the first page, 100 on the second page, etc. |
| <code>Next-Offset</code> | This is the offset to request the next page. With <code>forceFullPage=false</code>, the <code>Next-Offset</code> is equivalent to the <code>Start-Index+limit</code>, except on the last page. On the last page, the <code>Next-Offset</code> is omitted to indicate there are no further pages. |
| <code>Total-Count</code> | This is the total number of results before permissions are applied. This is not the total number of results for this search by this user, but it is an upper bound. Dividing this number by the limit gives the number of pages that will be required, though not every page will have the full number of results.<br>As described in the previous table, this header only appears on the first response, unless <code>forceTotalCount=true</code>. |

### Full Page Pagination

Full Page pagination ensures that every page, except the last one, has the same number of results, the number given by the limit parameter. To do this, JasperReports Server performs extra queries after filtering results for permission, until each page has the full number of results. Though small, the extra queries have a performance impact and may slow down the request. In addition, your client must read the HTTP header in every response to determine the offset value for the next page.

For full page pagination, set the pagination parameters of the resources service as follows:

| Arguments of resources for Full Page Pagination |   |   |
|---|---|---|
| Argument | Type/Value | Description |
| <code>limit</code> <br> | integer<br>default is 100 | Specifies the exact number of resources to return in each response. This is equivalent to the number of results per page. The default limit is 100. You can set the limit higher or lower if you want to process larger or smaller pages, respectively. |
| <code>offset</code> | integer | Specifies the overall offset to use for retrieving the next page of results. The default offset is 0 (first page). For subsequent pages, you must specify the value given by the <code>Next-Offset</code> header, as described in the next table. |
| <code>forceFullPage</code> | true | Setting this parameter to true enables full page pagination. Depending on the type of search and user permissions, this parameter can cause significant performance delays. |
| <code>forceTotalCount</code> | do not use | When <code>forceFullPage</code> is true, the <code>Total-Count</code> header is set in every response, even if this parameter is false by default. |

With each response, you must process the HTTP headers as follows:

| Headers in Responses for Full Page Pagination |   |
|---|---|
| Header | Description |
| <code>Result-Count</code> | This is the number of results that are contained in the current response. With full page pagination, it is equal to the limit in every response except for the last page. |
| <code>Start-Index</code> | The <code>Start-Index</code> in the response is equal to the offset specified in the request. It changes with every request-response. |
| <code>Next-Offset</code> | The server calculates this value based on the extra queries that it performed to fill the page with permission-filtered results. To avoid duplicate results or skipped results, your client must read this number and submit it as the offset in the request for the next page. When this value is omitted from the header, it indicates that there are no further pages. |
| <code>Total-Count</code> | This is the total number of results before permissions are applied. This is not the total number of results for this search by this user, but it is an upper bound. |

### No Pagination

In certain cases, you can turn off pagination. Use this for the small search request that you want to process as a whole, for example a listing of all reports in a folder. In this case, you receive and process all results in a single response and do not need to implement the logic for pagination. You should only use this for result sets that are known to be small.

To turn off pagination, set the pagination parameters of the resources service as follows:

| Arguments to resources for No Pagination |   |   |
|---|---|---|
| Argument | Type/Value | Description |
| <code>limit</code> <br> | 0 | To return all results without pagination, set limit=0. Do not set limit=0 for large searches, for example from the root of the repository, because it can cause significant delays and return a very large number of results. |
| <code>offset</code> | do not use | The default offset is 0, which is the start of the single page of results. |
| <code>forceFullPage</code> | do not use | This setting has no meaning when there is no limit. |
| <code>forceTotalCount</code> | do not use | The Total-Count header is included in the first (and only) response. Note that Total-Count is the intermediate, unfiltered count of results, not the number of results returned by this service. |

With each response, you must process the HTTP headers as follows:

| Headers in Responses for No Pagination |   |
|---|---|
| Header | Description |
| <code>Result-Count</code> | This is the number of results contained in the current response. Thus, this header indicates how many results you should process in the single response. |
| <code>Start-Index</code> | This is 0 for a single response containing all the search results. |
| <code>Next-Offset</code> | This header is omitted because there is no next page. |
| <code>Total-Count</code> | This is the total number of results before permissions are applied. It is of little use. |

## Viewing Resource Details

Use the GET method and a resource URI to request the resource's complete descriptor.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource?&lt;argument&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>expanded</code> | true\|false | When true, all nested resources are given as full descriptors. The default behavior, false, has all nested resources given as references. For more information, see [Local Resources](working-with-resources.md). |   |
| Options |   |   |   |
| <code>accept: application/json</code> (default)<br><code>accept: application/xml</code><br><code>accept: application/repository.folder+&lt;format&gt;</code> (specifically to view the folder resource) |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK - The response indicates the content-type and contain the corresponding descriptor, for example:<br><code>application/repository.dataType+json</code> |   |   | 404 Not Found - The specified resource is not found in the repository. |

## Creating a Resource

The POST and PUT methods offer alternative ways to create resources. Both take a resource descriptor but each handles the URL differently.

With the POST method, specify a folder in the URL, and the new resource ID is created automatically from the label attribute in its descriptor.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder?&lt;argument&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>createFolders</code> | true\|false | By default, this is true, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error. |   |
| Content-Type |   | Content |   |
| <code>application/repository.&lt;resourceType&gt;+json</code><br><code>application/repository.&lt;resourceType&gt;+xml</code> |   | A well-defined descriptor of the specified type and format. See [Resource Descriptors](resource-descriptors.md) |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

With the PUT method, specify a unique new resource ID as part of the URL. For more information, see [Resource URI](working-with-resources.md).

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource?&lt;arguments&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>createFolders</code> | true\|false | True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error. |   |
| <code>overwrite</code> | true\|false | When true, the resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false. |   |
| Content-Type |   | Content |   |
| <code>application/repository.&lt;resourceType&gt;+json</code><br><code>application/repository.&lt;resourceType&gt;+xml</code> |   | A well defined descriptor of the specified type and format. See [Resource Descriptors](resource-descriptors.md) |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

The POST method also supports a way to create complex resources and their nested resources in a single multipart request.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder</code> |   |   |
| Content-Type |   | Content |   |
| <code>multipart/form-data</code> |   | Root resource multipart item name: <code>resource</code><br>Root resource multipart Content-type and corresponding item names:<br>- `mondrianConnection`<br>- `schema` - Mondrian schema XML file<br>- `secureMondrianConnection`<br>    - `schema` - Mondrian schema XML file<br>    - `accessGrantSchemas.accessGrantSchema[{itemIndex}]` - XML file<br>- `semanticLayerDataSource`<br>    - `schema` - Domain schema XML file<br>    - `securityFile` - XML security file<br>    - `bundles.bundle[{bundleIndex}]` - Properties file for internationalization<br>- `reportUnit`<br>    - jrxml - Report unit JRXML file<br>    - `files.{fileName}` - Report unit attached resource file (for example, images) |   |
|   | **•** | <code>mondrianConnection</code> |   |
|   | **•** | <code>schema</code> - Mondrian schema XML file |   |
|   | **•** | <code>secureMondrianConnection</code> |   |
|   | **•** | <code>schema</code> - Mondrian schema XML file |   |
|   | **•** | <code>accessGrantSchemas.accessGrantSchema&#91;{itemIndex}&#93;</code> - XML file |   |
|   | **•** | <code>semanticLayerDataSource</code> |   |
|   | **•** | <code>schema</code> - Domain schema XML file |   |
|   | **•** | <code>securityFile</code> - XML security file |   |
|   | **•** | <code>bundles.bundle&#91;{bundleIndex}&#93;</code> - Properties file for internationalization |   |
|   | **•** | <code>reportUnit</code> |   |
|   | **•** | jrxml - Report unit JRXML file |   |
|   | **•** | <code>files.{fileName}</code> - Report unit attached resource file (for example, images) |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

## Modifying a Resource

Use the PUT method to overwrite an entire resource. PUT sends the entire descriptor for the resource. Specify the path of the target resource in the URL, and specify a resource of the same type in the descriptor. If you want to replace a resource of a different type, specify the `overwrite=true` argument. The `createFolders` argument isn't used for updates because the resource and the folders in its path must exist already.

The resource descriptor must completely describe the updated resource, not use individual fields. The descriptor must also use only references for nested resources, not other resources expanded inline. To update a local resource, use the PUT method with the hidden folder `_file` in the path, and send a complete descriptor for the updated resource. For more information, see [Local Resources](working-with-resources.md).

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource?&lt;arguments&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>overwrite</code> | true\|false | When true, the resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false. |   |
| Content-Type |   | Content |   |
| <code>application/repository.&lt;resourceType&gt;+json</code><br><code>application/repository.&lt;resourceType&gt;+xml</code> |   | A well defined descriptor of the specified type and format. See [Resource Descriptors](resource-descriptors.md). |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The resource was replaced and the response contains the full descriptor of the updated resource. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

## Copying a Resource

Copying a resource uses the Content-Location HTTP header to specify the source of the copy operation. If any resource descriptor is sent in the request, it is ignored.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder?&lt;arguments&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>createFolders</code> | true\|false | True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error. |   |
| <code>overwrite</code> | true\|false | When true, the target resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false. |   |
| Options |   |   |   |
| <code>Content-Location: {resourceSourceUri}</code> - Specifies the resource to be copied. |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just copied. |   |   | 404 Not Found - When the <code>{resourceSourceUri}</code> is not valid. |

## Moving a Resource

Moving a resource uses the PUT method, whereas copying it uses the POST method.

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder?&lt;arguments&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>createFolders</code> | true\|false | True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error. |   |
| <code>overwrite</code> | true\|false | When true, the target resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false. |   |
| Options |   |   |   |
| <code>Content-Location: {resourceSourceUri}</code> - Specifies the resource to be moved. |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just moved. |   |   | 404 Not Found - When the <code>{resourceSourceUri}</code> is not valid. |

## Deleting Resources

The DELETE method has two forms, one for single resources and one for multiple resources.

| Method | URL |   |   |
|---|---|---|---|
| DELETE | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource</code> <br> |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 204 No Content - The request always returns 204. If the resource existed, it has been deleted. |   |   | 204 No Content - The request always returns 204, even if the resource path is invalid. |

To delete multiple resources at once, specify multiple URIs with the `resourceUri` parameter.

| Method | URL |   |   |
|---|---|---|---|
| DELETE | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources?resourceUri={uri}&amp;...</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>resourceUri</code> | string | Specifies a resource to delete. You may need to encode the / characters in the URI with <code>%2F</code>. Repeat this parameter to delete multiple resources. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 204 No Content - The request always returns 204. The resources with valid URIs are deleted. |   |   | 204 No Content - The request always returns 204. No action is taken for invalid URIs. |
