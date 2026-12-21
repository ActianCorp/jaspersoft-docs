---
title: "Non-alphabetical Characters not Prioritized While Sorting Fields in Reports"
---

# Non-alphabetical Characters not Prioritized While Sorting Fields in Reports

When a user sorts a string column in Ad Hoc or JRXML reports, values that begin with non-alphabetical characters (for example, a hyphen (-)) are not sorted correctly. Instead of appearing first as they would in an ASCII sort, they are sorted among the alphabetical entries.

The values are ordered lexicographically using the Unicode codepoint sequence. This ordering ensures that basic characters follow the established ASCII sort order.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Non-alphabetical Characters not Prioritized While Sorting Fields in Reports</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`WEB-INF/classes/jasperreports.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.sorting.use.collator`</td>
<td colspan="2" markdown="span">Set the property value to `false` to use a standard Java string comparison, which is a simple, binary comparison based on the character's ASCII or Unicode value.</td>
</tr>
</table>
