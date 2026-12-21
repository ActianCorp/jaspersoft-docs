# The serverInfo Service

The `rest_v2/serverInfo` service returns the same information as the **About JasperReports Server** link in the user interface.

Use the following methods to verify the server information, such as version number and supported features for compatibility with your REST client application. Your application should also use the date and date-time patterns to interpret all date or date-time strings it receives from the server and to format all date and date-time strings it sends to the server.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo</code> |   |   |
| Options |   |   |   |
| <code>accept: application/xml</code><br><code>accept: application/json</code> |   |   |   |
| Return Value on Success |   | Typical Return Values on Failure |   |
| 200 OK – Body described below. |   | This request should always succeed when the server is running. |   |

The server returns a structure containing the information in the requested format, XML or JSON:

```
<serverInfo>
  <build>20141121_1750</build>
  <dateFormatPattern>yyyy-MM-dd</dateFormatPattern>
  <datetimeFormatPattern>yyyy-MM-dd'T'HH:mm:ss</datetimeFormatPattern>
  <edition>PRO</edition>
  <editionName>Enterprise</editionName>
  <features>Fusion AHD EXP DB AUD ANA MT </features>
  <licenseType>Commercial</licenseType>
  <version>6.0.0</version>
</serverInfo>

{
  "dateFormatPattern": "yyyy-MM-dd",
  "datetimeFormatPattern": "yyyy-MM-dd'T'HH:mm:ss",
  "version": "6.0.0",
  "edition": "PRO",
  "editionName": "Enterprise",
  "licenseType": "Commercial",
  "build": "20150527_1942",
  "features": "Fusion AHD EXP DB AUD ANA MT "
}
```

You can access each value separately with the following URLs. Note that some information does not apply to community editions of the server. The response is the raw value, XML or JSON are not accepted formats.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo/version</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo/edition</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver-pro/rest&#95;v2/serverInfo/editionName</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo/build</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver-pro/rest&#95;v2/serverInfo/licenseType</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver-pro/rest&#95;v2/serverInfo/features</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo/dateFormatPattern</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/serverInfo/datetimeFormatPattern</code> |   |   |
| Return Value on Success |   | Typical Return Values on Failure |   |
| 200 OK – The requested value. |   | These requests should always succeed when the server is running. |   |
