---
title: "Ad Hoc View Filter Type Changes in Ad Hoc Report"
---

# Ad Hoc View Filter Type Changes in Ad Hoc Report

When saving an Ad Hoc Report from Ad Hoc View, if the filter has more than a specified number of input values, the input control type changes from a multi-select dropdown to input text field in dependent reports. Increasing this value may negatively affect performance.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Set the Threshold for Ad Hoc Multi-Select Filter</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`applicationContext-semanticLayer.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`maxAvailableValues`</td>
<td colspan="2" markdown="span">Sets the threshold value for Ad Hoc filter input values. By default, the value is `10000`.</td>
</tr>
</table>
