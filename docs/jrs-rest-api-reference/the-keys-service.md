# The keys Service

The `rest_v2/keys` service allows you to list the cryptographic keys that have been added to the server's keystore. The keys in the list are identified by their key alias, the keys themselves are not given. The response never includes the server's own keys that it creates at installation time, only custom keys added to keystore by administrators using the `js-import` or `keytool` commands.

For more information about cryptographic keys and how to add them to the keystore, see the *JasperReports Server Security Guide*.

This service requires system administrator priviliges on the server (jasperadmin for Community Project, superuser for Professional Edition).

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver-pro/rest&#95;v2/keys/</code> |   |   |
| Options |   | Response |   |
| <code>accept:application/json</code> |   | A JSON object that lists custom keys, for example:<br><code>&#91; {&quot;alias&quot;: &quot;myCustomKeyAlias&quot;, &quot;algorithm&quot;: &quot;AES&quot;, &quot;label&quot;: &quot;My Custom Key&quot; }, {&quot;alias&quot;: &quot;productionServerKey&quot;, &quot;algorithm&quot;: &quot;AES&quot;}, {&quot;alias&quot;: &quot;testServerKey&quot;, &quot;algorithm&quot;: &quot;RSA&quot;} &#93;</code> |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The response contains the custom keys.<br>204 No Content – When there are no custom keys. |   |   | 401 Unauthorized – When system administrator credentials are not provided. |

You can use the response to create a list of keys available for import or export operations. When present, use the label to display the keys, otherwise use the alias. When specifying keys in import and export operations, specify them by alias. For more information, see [The export Service](the-export-service.md) and [The import Service](the-import-service.md).
