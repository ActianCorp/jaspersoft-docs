---
title: "The serverInfo Service"
---

# The serverInfo Service

The `rest_v2/serverInfo` service returns the same information as the **About JasperReports Server** link in the user interface.

Use the following methods to verify the server information, such as version number and supported features for compatibility with your REST client application. Your application should also use the date and date-time patterns to interpret all date or date-time strings it receives from the server and to format all date and date-time strings it sends to the server.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml`<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Return Value on Success</th>
<th colspan="2" markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="2" markdown="span">200 OK: Body described below.</td>
<td colspan="2" markdown="span">This request should always succeed when the server is running.</td>
</tr>
</table>

The server returns a structure containing the information in the requested format, XML, or JSON:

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

You can access each value separately with the following URLs. Note that some information does not apply to community editions of the server. The response is the raw value, XML, or JSON are not accepted formats.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo/version`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo/edition`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/serverInfo/editionName`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo/build`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/serverInfo/licenseType`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/serverInfo/features`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo/dateFormatPattern`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo/datetimeFormatPattern`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Return Value on Success</th>
<th colspan="2" markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="2" markdown="span">200 OK: The requested value.</td>
<td colspan="2" markdown="span">These requests should always succeed when the server is running.</td>
</tr>
</table>
