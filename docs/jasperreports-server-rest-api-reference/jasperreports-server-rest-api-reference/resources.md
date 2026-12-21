---
title: "The resources Service"
---

# <a id="top"></a>The resources Service

The `rest_v2/resources` service searches the repository and accesses the resources it contains. This service provides performance and consistent handling of resource descriptors for all repository resource types. The service has two formats. One format takes search parameters to find resources, and the other format takes a repository URI to access resource descriptors and file contents.

For further information, see:

- [Working With Resources](working_with_resources.md) for general guidelines about using descriptors.
- [Resource Descriptors](resource_descriptors.md) for a reference to every type of resource and its attributes.
- [Working With File Resources](file_resources.md) to download and upload file resources.
- [Working With Domains](metadata.md) to view domains and their nested resources.

This chapter includes the following sections:

- [Searching the Repository](#Searching_the_Repository)
- [Paginating Search Results](#Paginating_Search_Results)
- [Viewing Resource Details](#Viewing_Resource_Details)
- [Creating a Resource](#Creating_a_Resource)
- [Modifying a Resource](#Modifying_a_Resource)
- [Copying a Resource](#Copying_a_Resource)
- [Moving a Resource](#Moving_a_Resource)
- [Deleting Resources](#Deleting_Resources)

## <a id="Searching_the_Repository"></a>Searching the Repository

The resources service, when used without specifying any repository URI, is used to search the repository. The various parameters listed in the following table let you refine the search and specify how you receive search results. For example, the search and results pagination parameters can be used to implement an interface to repository resources in a REST client application.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="2" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="2" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`q`</td>
<td markdown="span">String</td>
<td markdown="span">Search for resources having the specified text in the name or description. Note that the search string does not match in the ID of resources.</td>
</tr>
<tr>
<td markdown="span">`folderUri`</td>
<td markdown="span">String</td>
<td markdown="span">The path of the base folder for the search.</td>
</tr>
<tr>
<td markdown="span">`recursive`</td>
<td markdown="span">true|false</td>
<td markdown="span">Indicates whether the search should include all subfolders recursively. When omitted, the default behavior is recursive (true).</td>
</tr>
<tr>
<td markdown="span">`excludeFolder`</td>
<td markdown="span">String</td>
<td markdown="span">A folder to exclude from the results, for example excludeFolder=/public.</td>
</tr>
<tr>
<td markdown="span">`type`</td>
<td markdown="span">String</td>
<td markdown="span">Match only resources of the given type. Valid types are listed in [Resource Descriptors](resource_descriptors.md), for example: `dataType`, `jdbcDataSource`, `reportUnit`, or `file`. Multiple type parameters are allowed. Wrong values are ignored.</td>
</tr>
<tr>
<td markdown="span">`accessType`</td>
<td markdown="span">viewed<br>|modified</td>
<td markdown="span">Filters the results by access events: `viewed` (by current user) or `modified` (by current user). By default, no access event filter is applied.</td>
</tr>
<tr>
<td markdown="span">`dependsOn`</td>
<td markdown="span">`/path/to/resource`</td>
<td markdown="span">Searches for all resources depending on the specified resource. Only data source and `reportUnit` resources may be specified. If this parameter is specified, then all the other parameters except pagination are ignored.</td>
</tr>
<tr>
<td markdown="span">`showHiddenItems`</td>
<td markdown="span">true|false</td>
<td markdown="span">When set to true, the results include nested local resources (in `_files`) as if they were in the repository. For more information, see [Local Resources](working_with_resources.md#Local_Resources). By default, hidden items are not shown (false).</td>
</tr>
<tr>
<td markdown="span">`favorites`</td>
<td markdown="span">true|false</td>
<td markdown="span">When it is set to true, the service lists the resources that are added to Favorites. By default favorites is false.</td>
</tr>
<tr>
<td markdown="span">`sortBy`</td>
<td markdown="span">optional<br>String</td>
<td markdown="span">One of the following strings representing a field in the results to sort by: `uri`, `label`, `description`, `type`, `creationDate`, `updateDate`, `accessTime`, or `popularity` (based on access events). By default, results are sorted alphabetically by label.</td>
</tr>
<tr>
<td colspan="2" markdown="span">`limit` <br>`offset` <br>`forceFullPage` <br>`forceTotalCount`</td>
<td markdown="span">Pagination is enabled by default, and the default limit is 100 results. By default, permissions are applied after raw results, such that the search returns fewer than 100 items but there are more pages of results. If you work with large repositories, you must handle pagination issues. These parameters are described in [Paginating Search Results](#Paginating_Search_Results).</td>
</tr>
<tr>
<th colspan="3" markdown="span">Options</th>
</tr>
<tr>
<td colspan="3" markdown="span">`accept: application/json` (default)<br>`accept: application/xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains a list of `resourceLookup` descriptors representing the results of the search.</td>
</tr>
</table>

The response of a search is a set of shortened descriptors showing only the common attributes of each resource. One additional attribute specifies the type of the resource. This allows the client to receive a list of resources for display or further processing quickly.

| `application/json` | `application/xml` |
| --- | --- |
| <code>&#91;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"uri" &#58;"/sample/resource/uri",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58;"Sample Label",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"description"&#58;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Sample Description",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"type"&#58;"folder"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"permissionMask"&#58;"0",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"creationDate"&#58;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"2013-07-04T12&#58;18&#58;47",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"updateDate"&#58;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"2013-07-04T12&#58;18&#58;47",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"version"&#58;"0"<br>&nbsp;&nbsp;&nbsp;&nbsp;&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;...<br>&#93;</code> | <code>&lt;resources&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;resourceLookup&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;uri&gt;/sample/resource/uri&lt;/uri&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;label&gt;Sample Label&lt;/label&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;description&gt;Sample Description<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/description&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;type&gt;folder&lt;/type&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;permissionMask&gt;0&lt;/permissionMask&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;creationDate&gt;2013-07-04T12&#58;18&#58;47<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/creationDate&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;updateDate&gt;2013-07-04T12&#58;18&#58;47<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/updateDate&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;version&gt;0&lt;/version&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;/resourceLookup&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;...<br>&lt;/resources&gt;</code> |

## <a id="Paginating_Search_Results"></a>Paginating Search Results

Paginating search results can speed up the user experience by making smaller queries and displaying the fewer results one page at a time. By default, a page is approximately 100 repository items. If and when users request another page, your application needs to send another request to the server with the same search parameters but an updated offset number that fetches the next page.

!!! note "Note"

    When any folder in your repository contains more than 100 subfolders and resources, then the search results are paginated by default. This means you will not receive all results in a single request. In this case, you must use the pagination parameters to obtain more pages or change the pagination strategy as explained below.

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
- If you are performing a sparse search, for example finding all reports that a given user has permission to access within an entire and large organization, then the results may have many partially full pages, all of differing lengths. In this case, you may prefer to use [Full Page Pagination](#Full_Page_Pagination).

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Arguments to resources for Default Pagination</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`limit` <br></td>
<td markdown="span">integer<br>default is 100</td>
<td markdown="span">This defines the page size, which is the maximum number of resources to return in each response. However, with default pagination, the response likely had less than this value of responses. The default limit is 100. You can set the limit higher or lower if you want to process generally larger or smaller pages, respectively.</td>
</tr>
<tr>
<td markdown="span">`offset`</td>
<td markdown="span">integer</td>
<td markdown="span">By setting the offset to a whole multiple of the limit, you select a specific page of the results. The default offset is 0 (first page). With a limit of 100, subsequent calls should set `offset=100` (second page), `offset=200` (third page), etc.</td>
</tr>
<tr>
<td markdown="span">`forceFullPage`</td>
<td markdown="span">false (default)</td>
<td markdown="span">The default is false, so you do not need to specify this parameter.</td>
</tr>
<tr>
<td markdown="span">`forceTotalCount`</td>
<td markdown="span">true|false</td>
<td markdown="span">When true, the `Total-Count` header is set in every paginated response, which impacts performance. When false, the default, the header is set in the first page only. Note that `Total-Count` is the intermediate, unfiltered count of results, not the number of results returned by this service.</td>
</tr>
</table>

With each response, you can process the HTTP headers to help you display the pagination controls:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Headers in Responses for Default Pagination</td>
</tr>
<tr>
<th markdown="span">Header</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`Result-Count`</td>
<td markdown="span">This is the number of results that are contained in the current response. It can be less than or equal to the limit.</td>
</tr>
<tr>
<td markdown="span">`Start-Index`</td>
<td markdown="span">The `Start-Index` in the response is equal to the offset specified in the request. With a `limit=100`, it is 0 on the first page, 100 on the second page, etc.</td>
</tr>
<tr>
<td markdown="span">`Next-Offset`</td>
<td markdown="span">This is the offset to request the next page. With `forceFullPage=false`, the `Next-Offset` is equivalent to the `Start-Index+limit`, except on the last page. On the last page, the `Next-Offset` is omitted to indicate there are no further pages.</td>
</tr>
<tr>
<td markdown="span">`Total-Count`</td>
<td markdown="span">This is the total number of results before permissions are applied. This is not the total number of results for this search by this user, but it is an upper bound. Dividing this number by the limit gives the number of pages that will be required, though not every page will have the full number of results.<br>As described in the previous table, this header only appears on the first response, unless `forceTotalCount=true`.</td>
</tr>
</table>

### <a id="Full_Page_Pagination"></a>Full Page Pagination

Full Page pagination ensures that every page, except the last one, has the same number of results, the number given by the limit parameter. To do this, JasperReports Server performs extra queries after filtering results for permission, until each page has the full number of results. Though small, the extra queries have a performance impact and may slow down the request. In addition, your client must read the HTTP header in every response to determine the offset value for the next page.

For full page pagination, set the pagination parameters of the resources service as follows:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Arguments of resources for Full Page Pagination</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`limit` <br></td>
<td markdown="span">integer<br>default is 100</td>
<td markdown="span">Specifies the exact number of resources to return in each response. This is equivalent to the number of results per page. The default limit is 100. You can set the limit higher or lower if you want to process larger or smaller pages, respectively.</td>
</tr>
<tr>
<td markdown="span">`offset`</td>
<td markdown="span">integer</td>
<td markdown="span">Specifies the overall offset to use for retrieving the next page of results. The default offset is 0 (first page). For subsequent pages, you must specify the value given by the `Next-Offset` header, as described in the next table.</td>
</tr>
<tr>
<td markdown="span">`forceFullPage`</td>
<td markdown="span">true</td>
<td markdown="span">Setting this parameter to true enables full page pagination. Depending on the type of search and user permissions, this parameter can cause significant performance delays.</td>
</tr>
<tr>
<td markdown="span">`forceTotalCount`</td>
<td markdown="span">do not use</td>
<td markdown="span">When `forceFullPage` is true, the `Total-Count` header is set in every response, even if this parameter is false by default.</td>
</tr>
</table>

With each response, you must process the HTTP headers as follows:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Headers in Responses for Full Page Pagination</td>
</tr>
<tr>
<th markdown="span">Header</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`Result-Count`</td>
<td markdown="span">This is the number of results that are contained in the current response. With full page pagination, it is equal to the limit in every response except for the last page.</td>
</tr>
<tr>
<td markdown="span">`Start-Index`</td>
<td markdown="span">The `Start-Index` in the response is equal to the offset specified in the request. It changes with every request-response.</td>
</tr>
<tr>
<td markdown="span">`Next-Offset`</td>
<td markdown="span">The server calculates this value based on the extra queries that it performed to fill the page with permission-filtered results. To avoid duplicate results or skipped results, your client must read this number and submit it as the offset in the request for the next page. When this value is omitted from the header, it indicates that there are no further pages.</td>
</tr>
<tr>
<td markdown="span">`Total-Count`</td>
<td markdown="span">This is the total number of results before permissions are applied. This is not the total number of results for this search by this user, but it is an upper bound.</td>
</tr>
</table>

### No Pagination

In certain cases, you can turn off pagination. Use this for the small search request that you want to process as a whole, for example a listing of all reports in a folder. In this case, you receive and process all results in a single response and do not need to implement the logic for pagination. You should only use this for result sets that are known to be small.

To turn off pagination, set the pagination parameters of the resources service as follows:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Arguments to resources for No Pagination</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`limit` <br></td>
<td markdown="span">0</td>
<td markdown="span">To return all results without pagination, set limit=0. Do not set limit=0 for large searches, for example from the root of the repository, because it can cause significant delays and return a very large number of results.</td>
</tr>
<tr>
<td markdown="span">`offset`</td>
<td markdown="span">do not use</td>
<td markdown="span">The default offset is 0, which is the start of the single page of results.</td>
</tr>
<tr>
<td markdown="span">`forceFullPage`</td>
<td markdown="span">do not use</td>
<td markdown="span">This setting has no meaning when there is no limit.</td>
</tr>
<tr>
<td markdown="span">`forceTotalCount`</td>
<td markdown="span">do not use</td>
<td markdown="span">The Total-Count header is included in the first (and only) response. Note that Total-Count is the intermediate, unfiltered count of results, not the number of results returned by this service.</td>
</tr>
</table>

With each response, you must process the HTTP headers as follows:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Headers in Responses for No Pagination</td>
</tr>
<tr>
<th markdown="span">Header</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`Result-Count`</td>
<td markdown="span">This is the number of results contained in the current response. Thus, this header indicates how many results you should process in the single response.</td>
</tr>
<tr>
<td markdown="span">`Start-Index`</td>
<td markdown="span">This is 0 for a single response containing all the search results.</td>
</tr>
<tr>
<td markdown="span">`Next-Offset`</td>
<td markdown="span">This header is omitted because there is no next page.</td>
</tr>
<tr>
<td markdown="span">`Total-Count`</td>
<td markdown="span">This is the total number of results before permissions are applied. It is of little use.</td>
</tr>
</table>

## <a id="Viewing_Resource_Details"></a>Viewing Resource Details

Use the GET method and a resource URI to request the resource's complete descriptor.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource?<argument>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`expanded`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">When true, all nested resources are given as full descriptors. The default behavior, false, has all nested resources given as references. For more information, see [Local Resources](working_with_resources.md#Local_Resources).</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json` (default)<br>`accept: application/xml`<br>`accept: application/repository.folder+<format>` (specifically to view the folder resource)</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The response indicates the content-type and contain the corresponding descriptor, for example:<br>`application/repository.dataType+json`</td>
<td markdown="span">404 Not Found - The specified resource is not found in the repository.</td>
</tr>
</table>

## <a id="Creating_a_Resource"></a>Creating a Resource

The POST and PUT methods offer alternative ways to create resources. Both take a resource descriptor but each handles the URL differently.

With the POST method, specify a folder in the URL, and the new resource ID is created automatically from the label attribute in its descriptor.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/folder?<argument>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`createFolders`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">By default, this is true, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/repository.<resourceType>+json`<br>`application/repository.<resourceType>+xml`</td>
<td colspan="2" markdown="span">A well-defined descriptor of the specified type and format. See [Resource Descriptors](resource_descriptors.md)</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created.</td>
<td markdown="span">400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor.</td>
</tr>
</table>

With the PUT method, specify a unique new resource ID as part of the URL. For more information, see [Resource URI](working_with_resources.md#Resource_URI).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`createFolders`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error.</td>
</tr>
<tr>
<td markdown="span">`overwrite`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">When true, the resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/repository.<resourceType>+json`<br>`application/repository.<resourceType>+xml`</td>
<td colspan="2" markdown="span">A well defined descriptor of the specified type and format. See [Resource Descriptors](resource_descriptors.md)</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created.</td>
<td markdown="span">400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor.</td>
</tr>
</table>

The POST method also supports a way to create complex resources and their nested resources in a single multipart request.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/folder`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`multipart/form-data`</td>
<td colspan="2" markdown="span">Root resource multipart item name: `resource`<br>Root resource multipart Content-type and corresponding item names:<br>- `mondrianConnection`<br>- `schema` - Mondrian schema XML file<br>- `secureMondrianConnection`<br> - `schema` - Mondrian schema XML file<br> - `accessGrantSchemas.accessGrantSchema[{itemIndex}]` - XML file<br>- `semanticLayerDataSource`<br> - `schema` - Domain schema XML file<br> - `securityFile` - XML security file<br> - `bundles.bundle[{bundleIndex}]` - Properties file for internationalization<br>- `reportUnit`<br> - jrxml - Report unit JRXML file<br> - `files.{fileName}` - Report unit attached resource file (for example, images)</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`mondrianConnection`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`schema` - Mondrian schema XML file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`secureMondrianConnection`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`schema` - Mondrian schema XML file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`accessGrantSchemas.accessGrantSchema[{itemIndex}]` - XML file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`semanticLayerDataSource`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`schema` - Domain schema XML file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`securityFile` - XML security file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`bundles.bundle[{bundleIndex}]` - Properties file for internationalization</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`reportUnit`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">jrxml - Report unit JRXML file</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`files.{fileName}` - Report unit attached resource file (for example, images)</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created.</td>
<td markdown="span">400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor.</td>
</tr>
</table>

## <a id="Modifying_a_Resource"></a>Modifying a Resource

Use the PUT method to overwrite an entire resource. PUT sends the entire descriptor for the resource. Specify the path of the target resource in the URL, and specify a resource of the same type in the descriptor. If you want to replace a resource of a different type, specify the `overwrite=true` argument. The `createFolders` argument isn't used for updates because the resource and the folders in its path must exist already.

The resource descriptor must completely describe the updated resource, not use individual fields. The descriptor must also use only references for nested resources, not other resources expanded inline. To update a local resource, use the PUT method with the hidden folder `_file` in the path, and send a complete descriptor for the updated resource. For more information, see [Local Resources](working_with_resources.md#Local_Resources).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`overwrite`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">When true, the resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/repository.<resourceType>+json`<br>`application/repository.<resourceType>+xml`</td>
<td colspan="2" markdown="span">A well defined descriptor of the specified type and format. See [Resource Descriptors](resource_descriptors.md).</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The resource was replaced and the response contains the full descriptor of the updated resource.</td>
<td markdown="span">400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor.</td>
</tr>
</table>

## <a id="Copying_a_Resource"></a>Copying a Resource

Copying a resource uses the Content-Location HTTP header to specify the source of the copy operation. If any resource descriptor is sent in the request, it is ignored.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/folder?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`createFolders`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error.</td>
</tr>
<tr>
<td markdown="span">`overwrite`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">When true, the target resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`Content-Location: {resourceSourceUri}` - Specifies the resource to be copied.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just copied.</td>
<td markdown="span">404 Not Found - When the `{resourceSourceUri}` is not valid.</td>
</tr>
</table>

## <a id="Moving_a_Resource"></a>Moving a Resource

Moving a resource uses the PUT method, whereas copying it uses the POST method.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/folder?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`createFolders`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">True by default, and the service will create all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error.</td>
</tr>
<tr>
<td markdown="span">`overwrite`</td>
<td markdown="span">true|false</td>
<td colspan="2" markdown="span">When true, the target resource given in the URL is overwritten even if it is a different type than the resource descriptor in the content. The default is false.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`Content-Location: {resourceSourceUri}` - Specifies the resource to be moved.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just moved.</td>
<td markdown="span">404 Not Found - When the `{resourceSourceUri}` is not valid.</td>
</tr>
</table>

## <a id="Deleting_Resources"></a>Deleting Resources

The DELETE method has two forms, one for single resources and one for multiple resources.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource` <br></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The request always returns 204. If the resource existed, it has been deleted.</td>
<td markdown="span">204 No Content - The request always returns 204, even if the resource path is invalid.</td>
</tr>
</table>

To delete multiple resources at once, specify multiple URIs with the `resourceUri` parameter.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources?resourceUri={uri}&...`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`resourceUri`</td>
<td markdown="span">string</td>
<td colspan="2" markdown="span">Specifies a resource to delete. You may need to encode the / characters in the URI with `%2F`. Repeat this parameter to delete multiple resources.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The request always returns 204. The resources with valid URIs are deleted.</td>
<td markdown="span">204 No Content - The request always returns 204. No action is taken for invalid URIs.</td>
</tr>
</table>
