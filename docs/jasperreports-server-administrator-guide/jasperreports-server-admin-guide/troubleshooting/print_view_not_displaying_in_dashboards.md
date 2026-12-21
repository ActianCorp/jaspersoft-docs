---
title: "Print View Not Displaying in Dashboards"
---

# <a id="top"></a>Print View Not Displaying in Dashboards

If you cannot display the Print view for a dashboard, there might be an issue with the size of the input control values. Input control values are passed as URL parameters on this page, and the application server can limit the length of the URL that includes the parameters.

To avoid this limit and allow large numbers of input control values in dashboard print view, edit the following configuration file or the equivalent in your application server.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configure Apache Tomcat to Accept Large Filter Values</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`<tomcat>/conf/server.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span"><code>&lt;Connector port="8080" protocol="HTTP/1.1"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connectionTimeout="20000"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;redirectPort="8443"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;URIEncoding="UTF-8"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maxPostSize="0"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maxHttpHeaderSize=65535 /&gt;</code></td>
<td colspan="2" markdown="span">Add the `maxHttpHeaderSize` parameter to set the number of bytes accepted in the URL by the app server; `"65535"` is equivalent to 64 KB. For more information, see the [Tomcat documentation](https://tomcat.apache.org/tomcat-9.0-doc/config/http.html).</td>
</tr>
</table>
