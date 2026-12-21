---
title: "Ad Hoc Filter With All Values Causing Error"
---

# <a id="top"></a>Ad Hoc Filter With All Values Causing Error

When using filters in the Ad Hoc Editor, your browser sends lists of values to the server with a `POST` operation. If you filter a field with tens or hundreds of thousands of distinct values, and then select all values, your browser sends megabytes of data in the `POST` operation. Some application servers are configured to reject such large inputs by default.

For example, if you select 100,000 values in an Ad Hoc filter on a default installation on Tomcat, Tomcat logs an error and redirect the user to the JasperReports Server home page. The Tomcat error log may contain the following entry:

```
2013-09-30 15:12:33,847 ERROR errorPage_jsp,http-8080-6:559 - stack trace of
exception that redirected to errorPage.jsp
java.lang.NullPointerException
```

If you apply filters to fields with large numbers of distinct values, make sure that your app server is configured to accept large input. The following table shows how to configure the Apache Tomcat. For other app servers, refer to your app server's documentation about `POST` operations.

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
<td markdown="span"><code>&lt;Connector port="8080" protocol="HTTP/1.1"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connectionTimeout="20000"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;redirectPort="8443"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;URIEncoding="UTF-8"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maxPostSize="0" /&gt;<br>or maxPostSize="-1" /&gt;</code></td>
<td colspan="2" markdown="span">Add the `maxPostSize` parameter to set the number of bytes accepted by the app server.<br>For Tomcat 8 and 9, "-1" indicates that there is no limit ([Tomcat 9 documentation](http://tomcat.apache.org/tomcat-9.0-doc/config/ajp.html)).</td>
</tr>
</table>
