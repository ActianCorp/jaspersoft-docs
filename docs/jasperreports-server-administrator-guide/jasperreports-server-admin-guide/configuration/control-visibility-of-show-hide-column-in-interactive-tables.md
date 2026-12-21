---
title: "Show or Hide Columns in Interactive Tables"
---

# Show or Hide Columns in Interactive Tables

JIVE action of show/hide columns is now enhanced to provide more control over which columns to display. You can now show or hide single/multiple columns.

You can enable or disable this feature by configuring three properties in the `WEB-INF/classes/jasperreports.properties` file, as listed in the table.

By default, these properties are enabled.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Show/Hide Columns in Interactive Tables</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`WEB-INF/classes/jasperreports.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.htmlviewer.menu.showColumns.visible`</td>
<td markdown="span">This property now allows you to control the visibility of the **Show columns** menu item in the JIVE report. By default, it is set to `true`.</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.htmlviewer.menu.hideColumn.visible`</td>
<td markdown="span">This property now allows you to control the visibility of the **Hide column** menu item in the JIVE report. By default, it is set to `true`.</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.htmlviewer.menu.showHideMultipleColumns.visible`</td>
<td markdown="span">This property now allows you to control the visibility of the **Show/Hide multiple columns** menu item in the JIVE report. By default, it is set to `true`.</td>
</tr>
</table>
