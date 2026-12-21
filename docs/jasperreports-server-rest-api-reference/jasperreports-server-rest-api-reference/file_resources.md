---
title: "Working With File Resources"
---

# <a id="top"></a>Working With File Resources

This chapter includes the following sections:

- [MIME Types](#MIME_Types)
- [Downloading File Resources](#Downloading_File_Resources)
- [Uploading File Resources](#Uploading_File_Resources)
- [Updating File Resources](#Updating_File_Resources)

## <a id="MIME_Types"></a>MIME Types

When downloading or uploading file contents, you must specify the MIME type (Multi-Purpose Internet Mail Extensions) that corresponds with the desired file type, as shown in the following table.

You can customize this list of MIME types in the server by editing the `contentTypeMapping` map in the file `.../WEB-INF/applicationContext-rest-services.xml`. You can change MIME types for predefined types, add MIME types, or add custom types.

**<a id="Table_MIME_Types"></a>MIME Types for File Contents**

| File Types | Corresponding MIME Types |
| --- | --- |
| `pdf` | `application/pdf` |
| `html` | `text/html` |
| `xls` | `application/xls` |
| `rtf` | `application/rtf` |
| `csv` | `text/csv` |
| `ods` | `application/vnd.oasis.opendocument.spreadsheet` |
| `odt` | `application/vnd.oasis.opendocument.text` |
| `txt` | `text/plain` |
| `docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
| `xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
| `font` | `font/*` <sup>\*</sup> |
| `img` | `image/*` <sup>\*</sup> |
| `jrxml` | `application/jrxml` |
| `jar` | `application/zip` |
| `prop` | `application/properties` |
| `jrtx` | `application/jrtx` |
| `xml` | `application/xml` |
| `css` | `text/css` |
| `accessGrantSchema` | `application/accessGrantSchema` |
| `olapMondrianSchema` | `application/olapMondrianSchema` |

<sup>\*</sup> For the font and img file types when using the HTTP URL, MIME types of font/\* and image/\* respectively continues to work. However, for the HTTPS URL the MIME type must be explicitly specified based on the type of font or image file used. For example, font/ttf, image/png.

## <a id="Downloading_File_Resources"></a>Downloading File Resources

There are two read operations on file resources:

- Viewing the file resource details to determine the file format.
- Downloading the binary file contents

To view the file resource details, specify the URL and the file descriptor type as follows:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/file/resource`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/repository.file+json`<br>`accept: application/repository.file+xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The response contains the file resource descriptor.</td>
<td markdown="span">404 Not Found - The specified resource is not found in the repository.</td>
</tr>
</table>

The type attribute of the file resource descriptor indicates the format of the contents. However, you can also download the binary file contents directly, with the format indicated by the MIME content-type of the response:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/file/resource`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The response content-type indicates the MIME type of the binary contents. See [MIME Types for File Contents](#Table_MIME_Types) for the list of MIME types that correspond to file resource types.</td>
<td markdown="span">404 Not Found - The specified resource is not found in the repository.</td>
</tr>
</table>

## <a id="Uploading_File_Resources"></a>Uploading File Resources

There are several ways of uploading file contents to create file resources. The simplest way is to POST a file descriptor containing the file in base64 encoding.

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
<td colspan="2" markdown="span">True by default, and the service creates all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/repository.file+json`<br>`application/repository.file+xml`</td>
<td colspan="2" markdown="span">A well-defined file resource descriptor, as described in [File](resource_descriptors.md#File). The contents of the file are base64-encoded in the `content` attribute of the descriptor.</td>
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

You can also create a file resource with a multipart form request. The request parameters contain information that becomes the name and description of the new file resource.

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
<td colspan="2" markdown="span">The request should include the following parameters:<br>- `label` - contains the name of the file resource<br>- `description` - contains a description for the resource<br>- `type` - contains a file type shown in [MIME Types for File Contents](#Table_MIME_Types)<br>- `data` - contains the file contents</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`label` - contains the name of the file resource</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`description` - contains a description for the resource</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`type` - contains a file type shown in [MIME Types for File Contents](#Table_MIME_Types)</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`data` - contains the file contents</td>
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

Another form allows you to create a file resource by direct streaming, without needing to create it first as a descriptor object. In this case, the required fields of the file descriptor are specified in the HTTP headers.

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
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`Content-Description: <file-description>` – Becomes the description field of the created file resource<br>`Content-Disposition: attachment; filename=<filename>` – Becomes the name of the file resource</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`{MIME type}`</td>
<td colspan="2" markdown="span">The MIME type from [MIME Types for File Contents](#Table_MIME_Types) that corresponds to the desired file type. The body of the request then contains the binary data representation of that file format.</td>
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

## <a id="Updating_File_Resources"></a>Updating File Resources

For an existing file resource, you can update its name, description, or file contents in several ways.

The simplest way is to PUT a file descriptor containing the new file in base64 encoding. This new definition of the file resource overwrites the previous one.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/repository.file+json`<br>`application/repository.file+xml`</td>
<td colspan="2" markdown="span">A well-defined file resource descriptor, as described in [File](resource_descriptors.md#File). The new contents of the file are base64-encoded in the `content` attribute of the descriptor.</td>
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

The second method allows you to update a file resource by direct streaming. You can specify the Content-Description and Content-Disposition headers to update the resource description or name, respectively.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources/path/to/resource`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`Content-Description: <file-description>` - Becomes the description field of the created file resource<br>`Content-Disposition: attachment; filename=<filename>` -Becomes the name of the file resource</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`{MIME type}`</td>
<td colspan="2" markdown="span">The MIME type from [MIME Types for File Contents](#Table_MIME_Types) that corresponds to the desired file type. The body of the request then contains the binary data representation of that file format.</td>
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
