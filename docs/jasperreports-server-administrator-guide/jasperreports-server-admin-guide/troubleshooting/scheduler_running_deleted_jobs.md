---
title: "Scheduler Running Deleted Jobs"
---

# <a id="top"></a>Scheduler Running Deleted Jobs

In some cases, old versions of JasperReports Server did not delete the scheduled jobs when deleting a report. These jobs cause errors when the scheduler tries to run them, but you can't remove the jobs through the user interface. The server no longer creates such `orphan` jobs, but they may appear again when you upgrade or import a catalog that contains them.

If you accidentally imported orphan jobs, make the configuration change shown below and restart your server.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Automatically Deleting Orphan Jobs</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-report-scheduling.xml`</td>
</tr>
<tr>
<td markdown="span">Entry</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`autoDeleteBrokenUriReportJob` <br></td>
<td markdown="span">`quartzScheduler` <br></td>
<td markdown="span">Change this property from `false` (the default) to `true`. Orphan jobs are detected and deleted just before they run, so all orphan jobs will be deleted gradually over time.</td>
</tr>
</table>
