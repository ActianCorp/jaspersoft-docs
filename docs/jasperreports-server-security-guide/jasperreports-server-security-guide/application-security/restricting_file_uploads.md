---
title: "Restricting File Uploads"
---

# <a id="top"></a>Restricting File Uploads

Several dialogs in JasperReports Server prompt the user to upload a file to the server. For performance and security reasons, you may want to restrict file uploads by name and size.

The following setting is the global file upload limit for the entire server. Any single upload that exceeds this limit triggers an error and a stack trace message. It is intended to be an absolute maximum to prevent a worse out-of-memory error that affects the entire server.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Global File Size Upload Limit</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`…/WEB-INF/js.config.properties`</td>
</tr>
<tr>
<th markdown="span">Property</th>
<th markdown="span">Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`file.upload.max.size`</td>
<td markdown="span">`-1` &lt;default></td>
<td markdown="span">Maximum size in bytes allowed for any file upload. The default value, -1, means that there is no limit to the file size, and a large enough file could cause an out-of-memory error in the JVM. Some file uploads such as importing through the UI are necessarily large and must be considered. Set this value larger than your largest expected import and smaller than your available memory.</td>
</tr>
</table>

The following settings apply to most file upload dialogs in the UI, such as uploading a JRXML or a JAR file to create a JasperReport in the repository. These settings in the `fileResourceValidator` bean restrict the file size and the filename pattern.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">File Upload Restrictions</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`…/WEB-INF/flows/fileResourceBeans.xml`</td>
</tr>
<tr>
<th markdown="span">Property</th>
<th markdown="span">Value</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`maxFileSize`</td>
<td markdown="span">`-1` &lt;default></td>
<td markdown="span">The maximum size in bytes allowed for a file uploaded through most UI dialogs. If an upload exceeds this limit, the server displays a helpful error message. The default value, -1, means that there is no limit to the file size, and an upload could reach the global limit if set, or an out-of-memory error. Usually, the files required in resources are smaller, and a limit of 10 MB is reasonable.</td>
</tr>
<tr>
<td markdown="span">`fileNameRegexp`</td>
<td markdown="span">`^.+$` &lt;default></td>
<td markdown="span">A regular expression that matches allowed file names. The default expression matches all filenames of one or more characters. A more restrictive expression such as \[a-zA-Z0-9\]{1,200}\\.\[a-zA-Z0-9\]{1,10} would limit uploads to alpha-numeric names with an extension.</td>
</tr>
<tr>
<td markdown="span">`fileNameValidationMessageKey`</td>
<td markdown="span">`<null/>` &lt;default></td>
<td markdown="span">The name of a Java property key whose value is a custom message to display when the uploaded filename does not match `fileNameRegexp`. For example, you could add the following line to WEB-INF/js.config.properties:<br>`my.filename.validation=The name of the uploaded filename must contain only alphanumeric characters and have a valid extension.`</td>
</tr>
</table>

The following setting restricts the extension of the uploaded file for the sub flows, when adding files to a composite resource like reports, for example, **Add Resource > JasperReport**. The upload dialog searches for files with the given extensions only.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">File Upload Extensions</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`<jasperserver-pro-war>/scripts/resource.locate.js`</td>
</tr>
<tr>
<th markdown="span">Property</th>
<th colspan="2" markdown="span">Value</th>
</tr>
<tr>
<td markdown="span">`ALLOWED_FILE_RESOURCE_EXTENSIONS`</td>
<td colspan="2" markdown="span">By default, the following extensions are allowed:<br>`"css", "ttf", "jpg", "jpeg", "gif", "bmp", "png", "jar", "jrxml", "properties", "jrtx", "xml", "agxml", "docx", "doc", "ppt", "pptx", "xls", "xlsx", "ods", "odt", "odp", "pdf", "rtf", "html"`<br>Add or remove extensions to change the file type restrictions.</td>
</tr>
</table>

The following setting restricts the extension of the uploaded file for adding individual files to the repository (for example, **Add Resource > File > JRXML**). The upload dialog browses only for files with the extensions that are mapped to resource types.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">File Upload Extensions</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`<jasperserver-pro-war>/scripts/resource.add.files.js`</td>
</tr>
<tr>
<th markdown="span">Property</th>
<th colspan="2" markdown="span">Value</th>
</tr>
<tr>
<td markdown="span">`typeToExtMap`</td>
<td colspan="2" markdown="span">This property specifies the mapping of resource types to the file extensions.<br>For example: `'img': ['jpg', 'jpeg', 'gif', 'bmp', 'png']`<br>Add or remove extensions to change the file type restrictions.</td>
</tr>
</table>
