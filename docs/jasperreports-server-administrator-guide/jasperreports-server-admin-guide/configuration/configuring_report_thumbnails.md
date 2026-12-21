---
title: "Configuring Report Thumbnails"
---

# <a id="top"></a>Configuring Report Thumbnails

The JasperReports Server REST API has the ability to generate and export thumbnail images (small preview images) of reports and dashboards. The JasperMobile apps for Android and iOS use this feature to display small tiles with the report or dashboard image.

For more information about the REST API, see the *JasperReports Server REST API Reference*.

By default, report thumbnails are not active. If you use the JasperMobile apps with your server, you should turn on the report thumbnails:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Report Thumbnails</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.spring.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`property.reportThumbnailServiceEnabled=false`</td>
<td markdown="span">When this property is set to `true`, JasperReports Server generates and sends report thumbnails in response to REST API requests. When it is set to `false`, report thumbnails are not generated. The default is false.</td>
</tr>
</table>
