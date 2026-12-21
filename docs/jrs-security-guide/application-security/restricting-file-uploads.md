# Restricting File Uploads

Several dialogs in JasperReports Server prompt the user to upload a file to the server. For performance and security reasons, you may want to restrict file uploads by name and size.

The following setting is the global file upload limit for the entire server. Any single upload that exceeds this limit triggers an error and a stack trace message. It is intended to be an absolute maximum to prevent a worse out-of-memory error that affects the entire server.

| Global File Size Upload Limit |   |   |
|---|---|---|
| Configuration File |   |   |
| …/WEB-INF/js.config.properties |   |   |
| Property | Value | Description |
| <code>file.upload.max.size</code> | <code>-1</code> &lt;default&gt; | Maximum size in bytes allowed for any file upload. The default value, -1, means that there is no limit to the file size, and a large enough file could cause an out-of-memory error in the JVM. Some file uploads such as importing through the UI are necessarily large and must be considered. Set this value larger than your largest expected import and smaller than your available memory. |

The following settings apply to most file upload dialogs in the UI, such as uploading a JRXML or a JAR file to create a JasperReport in the repository. These settings in the `fileResourceValidator` bean restrict the file size and the filename pattern.

| File Upload Restrictions |   |   |
|---|---|---|
| Configuration File |   |   |
| …/WEB-INF/flows/fileResourceBeans.xml |   |   |
| Property | Value | Description |
| <code>maxFileSize</code> | <code>-1</code> &lt;default&gt; | The maximum size in bytes allowed for a file uploaded through most UI dialogs. If an upload exceeds this limit, the server displays a helpful error message. The default value, -1, means that there is no limit to the file size, and an upload could reach the global limit if set, or an out-of-memory error. Usually, the files required in resources are smaller, and a limit of 10 MB is reasonable. |
| <code>fileNameRegexp</code> | <code>^.+&#36;</code> &lt;default&gt; | A regular expression that matches allowed file names. The default expression matches all filenames of one or more characters. A more restrictive expression such as \[a-zA-Z0-9\]{1,200}\\.\[a-zA-Z0-9\]{1,10} would limit uploads to alpha-numeric names with an extension. |
| <code>fileNameValidationMessageKey</code> | <code>&lt;null/&gt;</code> &lt;default&gt; | The name of a Java property key whose value is a custom message to display when the uploaded filename does not match <code>fileNameRegexp</code>. For example, you could add the following line to WEB-INF/js.config.properties:<br><code>my.filename.validation=The name of the uploaded filename must contain only alphanumeric characters and have a valid extension.</code> |

The following setting restricts the extension of the uploaded file for the sub flows, when adding files to a composite resource like reports, for example, Add Resource &gt; JasperReport. The upload dialog searches for files with the given extensions only.

| File Upload Extensions |   |   |
|---|---|---|
| Configuration File |   |   |
| &lt;jasperserver-pro-war&gt;/scripts/resource.locate.js |   |   |
| Property | Value |   |
| <code>ALLOWED&#95;FILE&#95;RESOURCE&#95;EXTENSIONS</code> | By default, the following extensions are allowed:<br><code>&quot;css&quot;, &quot;ttf&quot;, &quot;jpg&quot;, &quot;jpeg&quot;, &quot;gif&quot;, &quot;bmp&quot;, &quot;png&quot;, &quot;jar&quot;, &quot;jrxml&quot;, &quot;properties&quot;, &quot;jrtx&quot;, &quot;xml&quot;, &quot;agxml&quot;, &quot;docx&quot;, &quot;doc&quot;, &quot;ppt&quot;, &quot;pptx&quot;, &quot;xls&quot;, &quot;xlsx&quot;, &quot;ods&quot;, &quot;odt&quot;, &quot;odp&quot;, &quot;pdf&quot;, &quot;rtf&quot;, &quot;html&quot;</code><br>Add or remove extensions to change the file type restrictions. |   |

The following setting restricts the extension of the uploaded file for adding individual files to the repository (for example, Add Resource &gt; File &gt; JRXML). The upload dialog browses only for files with the extensions that are mapped to resource types.

| File Upload Extensions |   |   |
|---|---|---|
| Configuration File |   |   |
| &lt;jasperserver-pro-war&gt;/scripts/resource.add.files.js |   |   |
| Property | Value |   |
| <code>typeToExtMap</code> | This property specifies the mapping of resource types to the file extensions.<br>For example: <code>&#x27;img&#x27;: &#91;&#x27;jpg&#x27;, &#x27;jpeg&#x27;, &#x27;gif&#x27;, &#x27;bmp&#x27;, &#x27;png&#x27;&#93;</code><br>Add or remove extensions to change the file type restrictions. |   |
