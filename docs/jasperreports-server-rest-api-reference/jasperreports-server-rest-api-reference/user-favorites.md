---
title: "Working With Favorites"
---

# Working With Favorites

The rest_v2/favorites service provides methods that allow you to add the resources to Favorites for quick access, remove the resources from Favorites and see the starred resources in your list of Favorites.

This chapter includes the following sections:

- [Adding Resources to Favorites](#Adding)
- [Removing Resources from Favorites](#Removing)
- [Accessing Resources in Favorites](#Accessin)

## <a id="Adding"></a>Adding Resources to Favorites

Use the following method to add the resources to Favorites.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/favorites`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that contains the list of resource URIs to be added to Favorites.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful.</td>
<td markdown="span">400 Bad Request - Invalid request syntax.<br>403 Forbidden - When the logged-in user does not have permission to access the resource.<br>404 Not Found - When the resource specified in the request does not exist.<br></td>
</tr>
</table>

The following is an example of a sample payload.

Sample Request Payload:

```
{
    "favorites":[
     {
        "uri":"/public/audit/datasources/AuditDataSource_1"
     },
     {
        "uri":"/public/audit/datasources/AuditVirtualDataSource_1"
     }
   ]
}
```

Sample Response Payload:

```
{
    "favorites":[
     {
        "uri":"/public/audit/datasources/AuditDataSource_1"
     },
     {
        "uri":"/public/audit/datasources/AuditVirtualDataSource_1"
     }
   ]
}
```

If a user adds a resource to the Favorites and later an admin removes the user's access to resources, the entry stays in the `jifavoriteresource` table, but the user will not be able to view or remove the resources from the Favorites.

!!! note "Note"

    Local resources cannot be added to Favorites.

## <a id="Removing"></a>Removing Resources from Favorites

The following method is used to remove the starred resources from the Favorites.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/favorites/delete`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that contains the list of resource URIs to be deleted from Favorites.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The request was successful.</td>
<td markdown="span">400 Bad Request - Invalid request syntax.<br>403 Forbidden - When the logged-in user does not have permission to access the resource.<br>404 Not Found - When the resource specified in the request does not exist. <br></td>
</tr>
</table>

## <a id="Accessin"></a>Accessing Resources in Favorites

Use the following method to get the list of favorites. By default, favorites is false. For more information, see [Searching the Repository](resources.md#Searching_the_Repository).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources?favorites=true`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that lists the resources added to Favorites.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains a list of Favorites representing the results of the search.</td>
<td markdown="span">404 Not Found - When the resource specified in the request does not exist. <br>204 No content - When the resources added to Favorites are not found.<br></td>
</tr>
</table>
