---
title: "The permissions Service"
---

# The permissions Service

The `rest_v2/permissions` service reads and sets permissions on resources in the repository.

This chapter includes the following sections:

- [Permission Constants](#Permission_Constants)
- [Viewing Multiple Permissions](#Viewing_Multiple_Permissions)
- [Viewing a Single Permission](#Viewing_a_Single_Permission)
- [Setting Multiple Permissions](#Setting_Multiple_Permissions)
- [Setting a Single Permission](#Setting_a_Single_Permission)
- [Deleting Multiple Permissions](#Deleting_Multiple_Permissions)
- [Deleting a Single Permission](#Deleting_a_Single_Permission)

## <a id="Permission_Constants"></a>Permission Constants

In the permissions service, the syntax allows you to specify the resource, the recipient (user name or role name), and the permission value within the URL. This makes it simpler to set permissions because you do not need to send a resource descriptor to describe the permissions. To set, modify, or delete permissions, you must use credentials or login with a user that has "administer" permissions on the target resource.

The permissions for each user and each role are indicated by the following values. These values are not a true mask; they should be treated as constants:

    - No access: 0
    - Administer: 1
    - Read-only: 2
    - Read-write: 6
    - Read-delete: 18
    - Read-write-delete: 30
    - Execute-only: 32

Because a permission can apply to either a user or a role, the permissions service uses the concept of a *recipient*. A recipient specifies whether the permission applies to a user or a role, and gives the ID of the user or role, including any organization, for example:

`role:/ROLE_ADMINISTRATOR` (this is a root role and thus has no organization specified).

`user:/organization_1/joeuser`

Recipients are listed when viewing permissions, and they are also used to set a permission. A recipient can be specified in a URL parameter when allowed, but in this case, the slash (/) character must be encoded as `%2F`.

There are two qualities of a permission:

- The assigned permission is one that is set explicitly for a given resource and a given user or role. Not all permissions are assigned, in which case the permission is inherited from the parent folder.
- The effective permission is the permission that is being enforced, whether it is assigned or inherited.

!!! note "Note"

    There is one permission that is not defined: you cannot read or write the permission for ROLE_SUPERUSER on the root.

## <a id="Viewing_Multiple_Permissions"></a>Viewing Multiple Permissions

The GET method of the permissions service lists permissions on a given resource according to several arguments.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource/?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`effectivePermissions`</td>
<td markdown="span">Boolean<br>optional</td>
<td colspan="2" markdown="span">When set to true, the effective permissions are returned. By default, this argument is false and only assigned permissions are returned.</td>
</tr>
<tr>
<td markdown="span">`recipientType`</td>
<td markdown="span">String<br>optional</td>
<td colspan="2" markdown="span">Either `user` or `role`. When not specified, the recipient type is the role.</td>
</tr>
<tr>
<td markdown="span">`recipientId`</td>
<td markdown="span">String<br>optional</td>
<td colspan="2" markdown="span">Id of the user or role. In environments with multiple organizations, specify the organization as `%2F<orgID>%2F<recipientID>` (%2F is the / character).</td>
</tr>
<tr>
<td markdown="span">`resolveAll`</td>
<td markdown="span">Boolean<br>optional</td>
<td colspan="2" markdown="span">When set to true, shows the effective permissions for all users and all roles.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml (default)`<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body describes the requested permissions for the resource.</td>
<td markdown="span">400 Bad Request - When the recipient type is invalid.<br>404 Not Found - When the specified resource URI is not found in the repository or the recipient ID cannot be resolved.</td>
</tr>
</table>

For example, the following request shows all permission for a resource, similar to the permissions dialog in the user interface:

GET `http://localhost:8080/jasperserver-pro/rest_v2/permissions/public?resolveAll=true`

```
<permissions>
  <permission>
    <mask>0</mask>
    <recipient>user:/anonymousUser</recipient>
  </permission>
  <permission>
    <mask>0</mask>
    <recipient>user:/organization_1/CaliforniaUser</recipient>
  </permission>
  ...
  <permission>
    <mask>2</mask>
    <recipient>role:/ROLE_USER</recipient>
    <uri>/public</uri>
  </permission>
</permissions>
```

## <a id="Viewing_a_Single_Permission"></a>Viewing a Single Permission

Specify the recipient in the URL to see a specific assigned permission. To view effective permissions, use the form above.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource;recipient=<recipient>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`recipient`</td>
<td markdown="span">string required</td>
<td colspan="2" markdown="span">The recipient format specifies the `user` or `role`, the object ID, and the organization ID if necessary. The slash character must be encoded, for example:<br>`user:%2Forganization_1%2Fjoeuser`</td>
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
<td colspan="3" markdown="span">200 OK - The body describes the requested permission.</td>
<td markdown="span">404 Not Found - When the specified resource URI or recipient is invalid, or when the recipient does not have any assigned permission (only inherited).</td>
</tr>
</table>

## <a id="Setting_Multiple_Permissions"></a>Setting Multiple Permissions

The POST method assigns any number of permissions to any number of resources specified in the body of the request. All permissions must be newly assigned, and the request will fail if a recipient already has an assigned (not inherited) permission. Use the PUT method to update assigned permissions.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/collection+json`</td>
<td colspan="2" markdown="span">A JSON object that describes a set of permissions, for example:<br><code>&#123;<br>&nbsp;&nbsp;"permission" &#58;&#91;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"uri"&#58;"/properties",<br>&nbsp;&nbsp;&nbsp;&nbsp;"recipient"&#58;"role&#58;/ROLE&#95;USER",<br>&nbsp;&nbsp;&nbsp;&nbsp;"mask"&#58;"1"<br>&nbsp;&nbsp;&nbsp;&nbsp;&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"uri"&#58;"/properties",<br>&nbsp;&nbsp;&nbsp;&nbsp;"recipient"&#58;"role&#58;/ROLE&#95;ADMINISTRATOR",<br>&nbsp;&nbsp;&nbsp;&nbsp;"mask"&#58;"32"<br>&nbsp;&nbsp;&nbsp;&nbsp;&#125;<br>&#93;&#125;</code></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful.</td>
<td markdown="span">400 Bad Request - A permission is already assigned or the given permission mask is invalid.</td>
</tr>
</table>

The PUT method modifies exiting permissions (already assigned).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/collection+json`</td>
<td colspan="2" markdown="span">A JSON object that describes a set of permissions. Because a single resource is specified in the URL, all permissions apply to the same resource, and the server ignores the `uri` field in the JSON object.<br><code>&#123;<br>&nbsp;&nbsp;"permission" &#58;&#91;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"uri"&#58;"/foo",<br>&nbsp;&nbsp;&nbsp;&nbsp;"recipient"&#58;"role&#58;/organization&#95;1/ROLE&#95;MANAGER",<br>&nbsp;&nbsp;&nbsp;&nbsp;"mask"&#58;"30"<br>&nbsp;&nbsp;&nbsp;&nbsp;&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"uri"&#58;"/bar",<br>&nbsp;&nbsp;&nbsp;&nbsp;"recipient"&#58;"user&#58;/organization&#95;1/joeuser",<br>&nbsp;&nbsp;&nbsp;&nbsp;"mask"&#58;"32"<br>&nbsp;&nbsp;&nbsp;&nbsp;&#125;<br>&#93;&#125;</code></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The request was successful.</td>
<td markdown="span">400 Bad Request - If a recipient or mask is invalid.<br>404 Not Found - If the resource in the URL is invalid.</td>
</tr>
</table>

## <a id="Setting_a_Single_Permission"></a>Setting a Single Permission

The POST method accepts a single permission descriptor.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that describes a single permission on a single resource, for example:<br><code>&#123;<br>&nbsp;&nbsp;"uri"&#58;"/properties",<br>&nbsp;&nbsp;"recipient"&#58;"role&#58;/ROLE&#95;USER",<br>&nbsp;&nbsp;"mask"&#58;"1"<br>&#125;</code></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The request was successful.</td>
<td markdown="span">400 Bad Request - The permission is already assigned or the given mask is invalid.</td>
</tr>
</table>

The PUT method accepts a resource and recipient in the URL.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource;recipient=<recipient>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`recipient`</td>
<td markdown="span">string required</td>
<td colspan="2" markdown="span">The recipient format specifies the `user` or `role`, the organization if necessary, and the object ID. The slash characters must be encoded, for example:<br>`user:%2Forganization_1%2Fjoeuser`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that describes only the mask, for example:<br><code>&#123;<br>&nbsp;&nbsp;"uri"&#58; null,<br>&nbsp;&nbsp;"recipient"&#58; null,<br>&nbsp;&nbsp;"mask"&#58;"2"<br>&#125;</code></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The request was successful, and the response body contains the single permission that was modified.</td>
<td markdown="span">400 Bad Request - If the mask is invalid.<br>404 Not Found - If the resource or the recipient in the URL is invalid.</td>
</tr>
</table>

## <a id="Deleting_Multiple_Permissions"></a>Deleting Multiple Permissions

The DELETE method removes all assigned permissions from the designated resource. After returning successfully, all effective permissions for the resource are inherited.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The request was successful.</td>
<td markdown="span">404 Not Found - If the resource in the URL is invalid.</td>
</tr>
</table>

## <a id="Deleting_a_Single_Permission"></a>Deleting a Single Permission

Specify a recipient in the URL of the DELETE method to remove only that permission.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions/path/to/resource;recipient=<recipient>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`recipient`</td>
<td markdown="span">string required</td>
<td colspan="2" markdown="span">The recipient format specifies the `user` or `role`, the organization if necessary, and the object ID. The slash characters must be encoded, for example:<br>`user:%2Forganization_1%2Fjoeuser`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - The request was successful.</td>
<td markdown="span">404 Not Found - If the resource or the recipient in the URL is invalid.</td>
</tr>
</table>
