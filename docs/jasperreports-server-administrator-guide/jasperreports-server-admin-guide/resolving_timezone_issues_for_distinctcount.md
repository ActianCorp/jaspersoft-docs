---
title: "Ad Hoc Not Displaying Data Due To Timezone Issues"
---

# Ad Hoc Not Displaying Data Due To Timezone Issues

When the database and JasperReports Server operate in different timezones, it can lead to inaccurate calculations for distinct counts on timestamp data, which can result in ad hoc not displaying data for some date/time interval. To resolve this, the processing for distinct counts must be forced to occur entirely within JasperReports Server, ensuring a consistent timezone is used for all calculations.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuration for Distinct Count Calculation Method</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`WEB-INF/applicationContext-adhoc-dataStrategy.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span"><code>&lt;bean class="com.jaspersoft.ji.adhoc.strategy.AggregateConfig"&gt;&lt;property name="name" value="CountDistinct"/&gt;&lt;property name="functionName" value="CountDistinct"/&gt;&lt;&#33;-- distinct count not currently mapped directly to sql func --&gt;&lt;property name="calcMethod" value="sqlGroupBy"/&gt;&lt;/bean&gt;</code></td>
<td colspan="2" markdown="span">To enforce server-side processing for distinct counts, you must modify the `AggregateConfig` bean for `CountDistinct`. This involves changing the value of the `calcMethod` property from `sqlUnionAll` to `sqlGroupBy`.</td>
</tr>
</table>
