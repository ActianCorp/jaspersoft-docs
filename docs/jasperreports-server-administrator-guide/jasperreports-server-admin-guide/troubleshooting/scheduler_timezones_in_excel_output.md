---
title: "Scheduler Timezones in Excel Output"
---

# <a id="top"></a>Scheduler Timezones in Excel Output

When scheduling a report, you can specify the timezone that should be applied to the output instead of using the data source's timezone. This works for all outputs except Excel (XLS), both paginated and non-paginated. To overcome this limitation, you must explicitly enable timezone usage in XLS output.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Setting Timezones in Scheduled Excel (XLS) Reports</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/classes/jasperreports.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Value</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.export.xls.use.timezone` <br></td>
<td markdown="span">`true` <br></td>
<td markdown="span">Define this property as `true` to apply timezones in scheduled Excel (XLS) reports.</td>
</tr>
</table>

This property can also be defined on individual elements in the report's JRXML if only certain fields should apply the timezone.

# <a id="Incorrect"></a>Incorrect Time Stamp Pattern Appearing in Excel Export

When exporting reports to Excel, the time stamp appears in the following pattern "`mmm d, yyyy h:mm:ss \a`" instead of "`MMM d, yyyy h:mm:ss AM/PM`".

To resolve this, you need to add mapping to the map in `applicationContext.xml`. It ensures date patterns in Java 11 will convert to corresponding Excel date patterns. And Excel export will have the correct time stamp, that is, "`MMM d, yyyy h:mm:ss AM/PM`".

**To add the mapping**

1. Open the file `.../WEB-INF/applicationContext-webapp.xml` for editing.
2. Locate the `formatPatternsMap` bean and add the following new entry.

```
<entry key="d MMM, yyyy, h:mm:ss a" value="d MMM, yyyy h:mm:ss AM/PM"/>
```

1. Restart the server.
