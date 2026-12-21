# Working With File Resources

This chapter includes the following sections:

- MIME Types
- Downloading File Resources
- Uploading File Resources
- Updating File Resources

## MIME Types

When downloading or uploading file contents, you must specify the MIME type (Multi-Purpose Internet Mail Extensions) that corresponds with the desired file type, as shown in the following table.

You can customize this list of MIME types in the server by editing the `contentTypeMapping` map in the file `.../WEB-INF/applicationContext-rest-services.xml`. You can change MIME types for predefined types, add MIME types, or add custom types.

**MIME Types for File Contents**

| File Types | Corresponding MIME Types |
|---|---|
| <code>pdf</code> | <code>application/pdf</code> |
| <code>html</code> | <code>text/html</code> |
| <code>xls</code> | <code>application/xls</code> |
| <code>rtf</code> | <code>application/rtf</code> |
| <code>csv</code> | <code>text/csv</code> |
| <code>ods</code> | <code>application/vnd.oasis.opendocument.spreadsheet</code> |
| <code>odt</code> | <code>application/vnd.oasis.opendocument.text</code> |
| <code>txt</code> | <code>text/plain</code> |
| <code>docx</code> | <code>application/vnd.openxmlformats-officedocument.wordprocessingml.document</code> |
| <code>xlsx</code> | <code>application/vnd.openxmlformats-officedocument.spreadsheetml.sheet</code> |
| <code>font</code> | <code>font/&#42;</code> |
| <code>img</code> | <code>image/&#42;</code> |
| <code>jrxml</code> | <code>application/jrxml</code> |
| <code>jar</code> | <code>application/zip</code> |
| <code>prop</code> | <code>application/properties</code> |
| <code>jrtx</code> | <code>application/jrtx</code> |
| <code>xml</code> | <code>application/xml</code> |
| <code>css</code> | <code>text/css</code> |
| <code>accessGrantSchema</code> | <code>application/accessGrantSchema</code> |
| <code>olapMondrianSchema</code> | <code>application/olapMondrianSchema</code> |

## Downloading File Resources

There are two read operations on file resources:

- Viewing the file resource details to determine the file format
- Downloading the binary file contents

To view the file resource details, specify the URL and the file descriptor type as follows:

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/file/resource</code> |   |   |
| Options |   |   |   |
| <code>accept: application/repository.file+json</code><br><code>accept: application/repository.file+xml</code> |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK - The response contains the file resource descriptor. |   |   | 404 Not Found - The specified resource is not found in the repository. |

The type attribute of the file resource descriptor indicates the format of the contents. However, you can also download the binary file contents directly, with the format indicated by the MIME content-type of the response:

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/file/resource</code> |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK - The response content-type indicates the MIME type of the binary contents. See MIME Types for File Contents for the list of MIME types that correspond to file resource types. |   |   | 404 Not Found - The specified resource is not found in the repository. |

## Uploading File Resources

There are several ways of uploading file contents to create file resources. The simplest way is to POST a file descriptor containing the file in base64 encoding.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder?&lt;argument&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>createFolders</code> | true\|false | True by default, and the service creates all parent folders if they do not already exist. When set to false, the folders specified in the URL must all exist, otherwise the service returns an error. |   |
| Content-Type |   | Content |   |
| <code>application/repository.file+json</code><br><code>application/repository.file+xml</code> |   | A well-defined file resource descriptor, as described in [File](resource-descriptors.md). The contents of the file are base64-encoded in the <code>content</code> attribute of the descriptor. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

You can also create a file resource with a multipart form request. The request parameters contain information that becomes the name and description of the new file resource.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder</code> |   |   |
| Content-Type |   | Content |   |
| <code>multipart/form-data</code> |   | The request should include the following parameters:<br>- `label` - contains the name of the file resource<br>- `description` - contains a description for the resource<br>- `type` - contains a file type shown in MIME Types for File Contents<br>- `data` - contains the file contents |   |
|   | **•** | <code>label</code> - contains the name of the file resource |   |
|   | **•** | <code>description</code> - contains a description for the resource |   |
|   | **•** | <code>type</code> - contains a file type shown in MIME Types for File Contents |   |
|   | **•** | <code>data</code> - contains the file contents |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

Another form allows you to create a file resource by direct streaming, without needing to create it first as a descriptor object. In this case, the required fields of the file descriptor are specified in the HTTP headers.

| Method | URL |   |   |
|---|---|---|---|
| POST | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/folder</code> |   |   |
| Options |   |   |   |
| <code>Content-Description: &lt;file-description&gt;</code> – Becomes the description field of the created file resource<br><code>Content-Disposition: attachment; filename=&lt;filename&gt;</code> – Becomes the name of the file resource |   |   |   |
| Content-Type |   | Content |   |
| <code>{MIME type}</code> |   | The MIME type from MIME Types for File Contents that corresponds to the desired file type. The body of the request then contains the binary data representation of that file format. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

## Updating File Resources

For an existing file resource, you can update its name, description, or file contents in several ways.

The simplest way is to PUT a file descriptor containing the new file in base64 encoding. This new definition of the file resource overwrites the previous one.

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource</code> |   |   |
| Content-Type |   | Content |   |
| <code>application/repository.file+json</code><br><code>application/repository.file+xml</code> |   | A well-defined file resource descriptor, as described in [File](resource-descriptors.md). The new contents of the file are base64-encoded in the <code>content</code> attribute of the descriptor. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |

The second method allows you to update a file resource by direct streaming. You can specify the Content-Description and Content-Disposition headers to update the resource description or name, respectively.

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/resources/path/to/resource</code> |   |   |
| Options |   |   |   |
| <code>Content-Description: &lt;file-description&gt;</code> - Becomes the description field of the created file resource<br><code>Content-Disposition: attachment; filename=&lt;filename&gt;</code> -Becomes the name of the file resource |   |   |   |
| Content-Type |   | Content |   |
| <code>{MIME type}</code> |   | The MIME type from MIME Types for File Contents that corresponds to the desired file type. The body of the request then contains the binary data representation of that file format. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created - The request was successful and, for confirmation, the response contains the full descriptor of the resource that was just created. |   |   | 400 Bad Request - Mismatch between the content-type and the fields or syntax of the actual descriptor. |
