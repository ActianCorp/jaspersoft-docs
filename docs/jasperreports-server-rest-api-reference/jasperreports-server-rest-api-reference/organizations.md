---
title: "The organizations Service"
---

# The organizations Service

|   |   |
| --- | --- |
| ![](../assets/content/resources/images/pro-only-icon_28x28.png) | This section describes functionality that can be restricted by the software license for JasperReports Server. If you don’t see some of the options described in this section, your license may prohibit you from using them. To find out what you're licensed to use, or to upgrade your license, contact Jaspersoft. |

The `rest_v2/organizations` service provides methods that allow you to list, view, create, modify, and delete organizations (also known as tenants). Search functionality allows you to find organizations by name and retrieve hierarchies of organizations.

Because the organization ID is used in the URL, this service can operate only on organizations whose ID is less than 100 characters long and does not contain spaces or special symbols. As with resource IDs, the organization ID is permanent and cannot be modified for the life of the organization.

Only administrative users may access the organizations service. System admins (`superuser`) can operate on top-level organizations, and organization admins (`jasperadmin`) can operate on their own organization or any suborganizations.

This chapter includes the following sections:

- [Searching for Organizations](#Searching_for_Organizations)
- [Viewing an Organization](#Viewing_an_Organization)
- [Creating an Organization](#Creating_an_Organization)
- [Modifying Organization Properties](#Modifying_Organization_Properties)
- [Setting the Theme of an Organization](#Setting_the_Theme_of_an_Organization)
- [Deleting an Organization](#Deleting_an_Organization)

## <a id="Searching_for_Organizations"></a>Searching for Organizations

The GET method without any organization ID searches for organizations by ID, alias, or display name. If no search is specified, it returns a list of all organizations. Searches and listings start from but do not include the logged-in user’s organization or the specified base (`rootTenantId`).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`q`</td>
<td markdown="span">Optional<br>String</td>
<td colspan="2" markdown="span">Specify a string or substring to match the organization ID, alias, or name of any organization. The search is not case-sensitive. Only the matching organizations are returned in the results, regardless of their hierarchy.</td>
</tr>
<tr>
<td markdown="span">`includeParents`</td>
<td markdown="span">Optional<br>Boolean</td>
<td colspan="2" markdown="span">When used with a search, the result includes the parent hierarchy of each matching organization. When not specified, this argument is false by default.</td>
</tr>
<tr>
<td markdown="span">`rootTenantId`</td>
<td markdown="span">Optional<br>String</td>
<td colspan="2" markdown="span">Specifies an organization ID as a base for searching and listing child organizations. The base is not included in the results. Regardless of this base, the `tenantFolderURI` values in the result are always relative to the logged-in user’s organization. When not specified, the default base is the logged-in user’s organization.</td>
</tr>
<tr>
<td markdown="span">`sortBy`</td>
<td markdown="span">Optional<br>String</td>
<td colspan="2" markdown="span">Specifies a sort order for results. When not specified, lists of organizations are in the order that they were created. The possible values are:<br>`name` - Sort results alphabetically by organization name.<br>`alias` - Sort results alphabetically by organization alias.<br>`id` - Sort results alphabetically by organization ID.</td>
</tr>
<tr>
<td colspan="4" markdown="span">Options</td>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml` (default)<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The content is a set of descriptors for all organizations in the result.<br>204 No Content - The search did not return any organizations.</td>
<td markdown="span"> </td>
</tr>
</table>

The following example shows a search for an organization and its parent hierarchy:

`GET http://localhost:8080/jasperserver-pro/rest_v2/organizations?q=acc&includeParents=true`

This request has the following response, as viewed by the superuser at the root of the organization hierarchy:

```
<organizations>
  <organization>
    <alias>Finance</alias>
    <id>Finance</id>
    <parentId>organizations</parentId>
    <tenantDesc></tenantDesc>
    <tenantFolderUri>/organizations/Finance</tenantFolderUri>
    <tenantName>Finance</tenantName>
    <tenantUri>/Finance</tenantUri>
    <theme>default</theme>
  </organization>
  
  <organization>
    <alias>Accounts</alias>
    <id>Accounts</id>
    <parentId>Finance</parentId>
    <tenantDesc></tenantDesc>
    <tenantFolderUri>/organizations/Finance/organizations/Accounts</tenantFolderUri>
    <tenantName>Accounts</tenantName>
    <tenantUri>/Finance/Accounts</tenantUri>
    <theme>default</theme>
  </organization>
</organizations>
```

## <a id="Viewing_an_Organization"></a>Viewing an Organization

The GET method with an organization ID retrieves a single descriptor containing the list of properties for the organization. When you specify an organization, use its unique ID, not its path.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/organizationID`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml` (default)<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The content is the descriptor for the given organization.</td>
<td markdown="span">404 Not Found - When the ID does not match any organization. The content includes an error message.<br>403 Forbidden - When the logged-in user does not have permission to view the given organization</td>
</tr>
</table>

The organization descriptor is identical to the one returned when searching or listing an organization, but only a single descriptor is ever returned. The following example shows the descriptor in JSON format:

```
{
  "id":"Finance",
  "alias":"Finance",
  "parentId":"organizations",
  "tenantName":"Finance",
  "tenantDesc":" ",
  "tenantNote":null,
  "tenantUri":"/Finance",
  "tenantFolderUri":"/organizations/Finance",
  "theme":"default"
}
```

## <a id="Creating_an_Organization"></a>Creating an Organization

To create an organization, put all information in an organization descriptor, and include it in a POST request to the organizations service, with no ID specified in the URL. The organization is created in the organization specified by the `parentId` value of the descriptor.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations?<argument>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`createDefaultUsers`</td>
<th markdown="span">Optional<br>Boolean</th>
<td colspan="2" markdown="span">Set this argument to false to suppress the creation of default users (`joeuser`, `jasperadmin`) in the new organization. When not specified, the default behavior is true and organizations are created with the standard default users.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`<br>`application/json`</td>
<td colspan="2" markdown="span">A partial or complete organization descriptor that includes the desired properties for the organization.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The organization was successfully created using the values in the descriptor or default values if missing.</td>
<td markdown="span">404 Not Found - When the ID of the parent organization cannot be resolved.<br>400 Bad Request - When the ID or alias of the new organization is not unique on the server, or when the ID in the description contains illegal symbols. The following symbols are not allowed:<br>`id` and `alias`: `~!+-#$%^|`<br>`tenantName`: `|&*?<>/\`</td>
</tr>
</table>

The descriptor sent in the request should contain all the properties you want to set on the new organization. Specify the `parentId` value to set the parent of the organization, not the `tenantUri` or `tenantFolderUri` properties. The following example shows the descriptor in JSON format:

```
{
  "id":"Audit",
  "alias":"Audit",
  "parentId":"Finance",
  "tenantName":"Audit",
  "tenantDesc":"Audit Department of Finance",
  "theme":"default"
}
```

However, all properties have defaults or can be determined based on the alias value. The minimal descriptor necessary to create an organization is simply the alias property. In this case, the organization is created as a child of the logged-in user’s home organization. For example, if the `superuser` posts the following descriptor, the server creates an organization with the name, ID, and alias of `HR` as a child of the root organization:

```
{
  "alias":"HR"
}
```

## <a id="Modifying_Organization_Properties"></a>Modifying Organization Properties

To modify the properties of an organization, use the PUT method and specify the organization ID in the URL. The request must include an organization descriptor with the values you want to change. You cannot change the ID of an organization, only its name (used for display) and its alias (used for logging in).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/organizationID/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`<br>`application/json`</td>
<td colspan="2" markdown="span">A partial organization descriptor that includes the properties to change. Do not specify the following properties:<br>`id` - The organization ID is permanent and can never be modified.<br>`parentId` - Organizations cannot change parents.<br>`tenantUri` - Organizations cannot change the organization hierarchy.<br>`tenantFolderUri` - The organization folder is automatically based on its parent, which cannot be changed.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK – The organization was successfully updated.</td>
<td markdown="span">400 Bad Request – When some dependent resources cannot be resolved.</td>
</tr>
</table>

The following example shows a descriptor sent to update the name and description of an organization:

```
{
  "tenantName":"Audit Dept",
  "tenantDesc":"Audit Department of Finance Division"
}
```

## <a id="Setting_the_Theme_of_an_Organization"></a>Setting the Theme of an Organization

A theme determines how the JasperReports Server interface appears to users. The administrator can create and set different themes for each organization. To set a theme through web services, use the PUT method of the REST organizations service to modify the corresponding property of the desired organization.

For example:

`PUT http://localhost:8080/jasperserver-pro/rest_v2/organizations/Audit`

```
{
  "theme":"jasper_dark"
}
```

For more information about the themes, see the *JasperReports Server Administrator Guide*.

## <a id="Deleting_an_Organization"></a>Deleting an Organization

To delete an organization, use the DELETE method and specify the organization ID in the URL. When deleting an organization, all of its resources in the repository, all of its suborganizations, all of its users, and all of its roles are permanently deleted.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/organizationID/`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The organization was successfully deleted.</td>
<td markdown="span">400 Bad Request - When attempting to delete the organization of the logged-in user.<br>404 Not Found - When the ID of the organization cannot be resolved.</td>
</tr>
</table>
