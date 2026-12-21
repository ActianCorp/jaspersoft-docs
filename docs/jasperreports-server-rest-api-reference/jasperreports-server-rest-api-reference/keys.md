---
title: "The keys Service"
---

# <a id="top"></a>The keys Service

The `rest_v2/keys` service allows you to list the cryptographic keys that have been added to the server's keystore. The keys in the list are identified by their key alias, the keys themselves are not given. The response never includes the server's own keys that it creates at installation time, only custom keys added to keystore by administrators using the `js-import` or `keytool` commands.

For more information about cryptographic keys and how to add them to the keystore, see the *JasperReports Server Security Guide*.

This service requires system administrator priviliges on the server (jasperadmin for Community Project, superuser for Professional Edition).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/keys/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Options</th>
<th colspan="2" markdown="span">Response</th>
</tr>
<tr>
<td colspan="2" markdown="span">`accept:application/json`</td>
<td colspan="2" markdown="span">A JSON object that lists custom keys, for example:<br><code>&#91;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;"alias"&#58; "myCustomKeyAlias", "algorithm"&#58; "AES",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"label"&#58; "My Custom Key" &#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;"alias"&#58; "productionServerKey", "algorithm"&#58; "AES"&#125;,<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;"alias"&#58; "testServerKey", "algorithm"&#58; "RSA"&#125;<br>&#93;</code></td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK – The response contains the custom keys.<br>204 No Content – When there are no custom keys.</td>
<td markdown="span">401 Unauthorized – When system administrator credentials are not provided.</td>
</tr>
</table>

You can use the response to create a list of keys available for import or export operations. When present, use the label to display the keys, otherwise use the alias. When specifying keys in import and export operations, specify them by alias. For more information, see [The export Service](export.md) and [The import Service](import.md).
