---
title: "Configuring the Online Help"
---

# <a id="top"></a>Configuring the Online Help

JasperReports Server professional edition includes an online help system that describes the web interface. If your users don't have Internet connectivity, or if you don't want to provide access to this system, you can configure the server to hide the help links completely.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Online Help Configuration Options</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-webHelp.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`showHelp`</td>
<td markdown="span">`webHelp`</td>
<td markdown="span">Determines whether the help links are displayed in the JasperReports Server web UI. Valid values are `true` and `false`.<br>The **Help** link appears at the top right corner of the web UI's pages.</td>
</tr>
<tr>
<td markdown="span">`hostURL`</td>
<td markdown="span">`webHelp`</td>
<td markdown="span">Indicates the name of the computer hosting the web server where the help is running. The value depends on the version of JasperReports Server. Do not change this value.</td>
</tr>
<tr>
<td markdown="span">`pagePrefix`</td>
<td markdown="span">`webHelp`</td>
<td markdown="span">Defines the default page name to pass to the web server hosting the help system. The only valid value is `Default_CSH.htm` for this property.</td>
</tr>
<tr>
<td markdown="span">`helpContextMap`</td>
<td markdown="span">`webHelp`</td>
<td markdown="span">Maps contexts in the application to topic identifiers in the help system. Many pages in the web application are configured for context-sensitivity. When a user clicks `Help` on such a page, JasperReports Server loads a specific topic in the help system. The topic that appears is determined by a map in the `applicationContext-webHelp.xml` file. The only valid values are the defaults.</td>
</tr>
</table>
