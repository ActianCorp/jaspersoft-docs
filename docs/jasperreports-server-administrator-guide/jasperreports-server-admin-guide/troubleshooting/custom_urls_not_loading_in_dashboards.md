---
title: "Custom URLs Not Loading in Dashboards"
---

# <a id="top"></a>Custom URLs Not Loading in Dashboards

Dashboards allow you to specify frames that contain web pages loaded from custom URLs specified when designing the dashboard. These URLs can even include parameters from input controls. If the URL takes too long to load, JasperReports Server will display an error message instead of the content.

If you expect the custom URL to take longer than 10 seconds, you can change the default timeout as follows:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring the Dashboard URL Loading Timeout</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../scripts/dashboard.designer.js`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`CUSTOM_URL_IFRAME_TIMEOUT`</td>
<td colspan="2" markdown="span">Time in milliseconds that the server will allow a custom URL to load in a dashboard before displaying an error. The setting takes effect immediately when the file is saved, there is no need to restart the server.</td>
</tr>
</table>
