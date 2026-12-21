---
title: "Performance Issue with Scheduled Jobs After Upgrade"
---

# Performance Issue with Scheduled Jobs After Upgrade

When upgrading from JasperReports Server 7.5 to 8.0, the scheduled jobs take longer to run. The report query is run less than a minute but it takes hours for the report engine to render the output file. This is because starting JasperReports Server 7.8, the instance name for the scheduler has changed from `quartzScheduler` to `JasperServerScheduler`. As a result, after upgrading to JasperReports Server 8.0, you may observe that scheduled jobs for the same report are duplicated in the system. This duplication occurs because each job is associated with both the old and new scheduler names within the Quartz tables.

To handle this, a new property `remove.duplicate.quartz.instance` is added in the `js.quartz.properties` file. This property can be set to either `true` or `false` depending on the requirement. By default, this property is set to `remove.duplicate.quartz.instance=false`.

<table markdown="1">
<tr>
<td markdown="span">Value</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`false`</td>
<td colspan="2" markdown="span">Scheduler shall start normally without checking for multiple instances resulting in duplicate jobs.</td>
</tr>
<tr>
<td markdown="span">`true`</td>
<td colspan="2" markdown="span">System checks for duplicate scheduler instances. When multiple instances are found, existing jobs are moved to the instance specified in the `js.quartz.base.properties` file.</td>
</tr>
</table>
