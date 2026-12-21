---
title: "Configuring the Scheduler"
---

# <a id="top"></a>Configuring the Scheduler

The scheduler runs reports in the background according to a user-defined schedule (also called a job). You can configure the following aspects of the scheduler:

- [Configuring the Scheduler Misfire Policy](#Misfire_Policy)
- [Configuring Scheduler Failure Notifications](#Failure_Notifications)
- [Restricting File System Output](#Restricting_File_System_Output)
- [Removing Report Scheduling Interval Options](#Removing_Report_Scheduling_Interval)
- [Adding a Holiday Exclusion Calendar](#Adding_a_Holiday_Exclusion_Calendar)
- [Changing the Default Output Folder](#Changing_the_Default_Output_Folder)
- [Configuring the Scheduler for Dashboards](#Configuring_the_Scheduler_for_Dashboards)
- [Configuring the Scheduler to Fetch Attributes for Graph API](#Configuring_Schedule_to_fetch_attributes)
- [Setting Properties in the jasperserver_config.properties File](#Setting_jasperserver_config.properties_file)

## <a id="Misfire_Policy"></a>Configuring the Scheduler Misfire Policy

A scheduler misfire occurs when the scheduler cannot run a report at the designated time, for example because JasperReports Server is offline, its database is offline, or the number of threads is limited. In this case, you can configure the behavior of the scheduler to retry the report or skip the scheduled run.

You can set a different misfire policy for each kind of job schedule: single job, repeating job, and calendar job. Misfire policies are defined in the Quartz Scheduler documentation and other online resources:

[https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-05.html](https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-05.html)

[https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-06.html](https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-06.html)

[https://nurkiewicz.com/2012/04/quartz-scheduler-misfire-instructions.html](https://nurkiewicz.com/2012/04/quartz-scheduler-misfire-instructions.html)

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Configuring Scheduler Misfire Policy</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.quartz.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`report.quartz.misfirepolicy.singlesimplejob`</td>
<td markdown="span">Sets the misfire policy for single jobs to one of the following:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_NOW`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`SMART_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_FIRE_NOW`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`</td>
</tr>
<tr>
<td markdown="span">`report.quartz.misfirepolicy.repeatingsimplejob`</td>
<td markdown="span">Sets the misfire policy for repeating jobs to one of the following values:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_NOW`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NEXT_WITH_EXISTING_COUNT`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_EXISTING_REPEAT_COUNT`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_REMAINING_REPEAT_COUNT`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`SMART_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_FIRE_NOW`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_RESCHEDULE_NEXT_WITH_EXISTING_COUNT`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_EXISTING_REPEAT_COUNT`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_REMAINING_REPEAT_COUNT`</td>
</tr>
<tr>
<td markdown="span">`report.quartz.misfirepolicy.calendarjob`</td>
<td markdown="span">Sets the misfire policy for jobs with calendar recursion to one of the following values:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_ONCE_NOW`<br>- `MISFIRE_INSTRUCTION_DO_NOTHING`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`SMART_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_FIRE_ONCE_NOW`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MISFIRE_INSTRUCTION_DO_NOTHING`</td>
</tr>
</table>

When importing scheduled jobs, all calendar jobs with misfired triggers are re-executed. This results in unwanted and unplanned executions. This can be overcome by changing the Misfire policy on the server. But, that will impact all other jobs along with the calendar trigger.

To avoid changing the misfire policy globally for all jobs with trigger, two new properties `calenderTrigger.resetStartTimeOnImport` and `simpleTrigger.resetStartTimeOnImport` are added in the `js.quartz.properties` file. The new properties skip firing calendar jobs right after import, and job is executed at the next trigger (calendar or simple) time.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Configuring Scheduler Misfire Policy</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.quartz.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`calenderTrigger.resetStartTimeOnImport`</td>
<td markdown="span">By default, `calenderTrigger.resetStartTimeOnImport=false`. If set to `true`, then while importing the job, start time is recalculated to the import time. And, the job execution starts in the future based on the condition set in calendar trigger.</td>
</tr>
<tr>
<td markdown="span">`simpleTrigger.resetStartTimeOnImport`</td>
<td markdown="span">By default, `simpleTrigger.resetStartTimeOnImport=false`. If set to `true`, then job start time is refreshed to current time.<br>!!! note "Note" For old jobs with simple triggers that were completed, but remained in the system, the jobs are executed again because the start time recalculated to the current time.</td>
</tr>
</table>

## <a id="Failure_Notifications"></a>Configuring Scheduler Failure Notifications

By default, if a scheduled report runs but causes an error, the scheduler sends an email to the schedule owner and to all JasperReports Server administrators in the same organization. This is in addition to any failure notification addresses specified on the **Notifications** tab of the scheduler wizard. To receive these scheduler failure alerts, administrators must have valid email addresses defined in their user accounts.

You can also configure the scheduler to send failure notifications to different users based on roles, or turn off failure notifications.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring Scheduler Failure Notifications</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">**.../WEB-INF/applicationContext-report-scheduling.xml**</td>
</tr>
<tr>
<td markdown="span">Entry Key</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">**administrator<br>Role**</td>
<td markdown="span">**quartz<br>Scheduler**</td>
<td markdown="span">This setting determines the role to which the scheduler failure notifications will be sent. All users in the organization with this role and a valid email address defined in their user profile will receive the email notification. By default, this setting is `ROLE_ADMINISTRATOR`.</td>
</tr>
<tr>
<td markdown="span">`disableSendingAlertToAdmin`</td>
<td markdown="span">`quartzScheduler`</td>
<td markdown="span">Disables or allows failure notifications to be sent to the role in the previous setting. By default, this setting is `false`, meaning that notifications are sent. Set this value to `true` to disable scheduler failure notifications being sent to administrators (or the role defined above).</td>
</tr>
<tr>
<td markdown="span">`disableSendingAlertToOwner`</td>
<td markdown="span">`quartzScheduler`</td>
<td markdown="span">Disables or allows failure notifications to be sent to the schedule owner. By default, this setting is `false`, meaning that notifications are sent. Set this value to `true` to disable scheduler failure notifications to the schedule owner.</td>
</tr>
</table>

## <a id="Restricting_File_System_Output"></a>Restricting File System Output

The scheduler outputs reports through several channels. Most reports are emailed, but reports can also be written to FTP folders. You can also configure the scheduler to write reports to the server's local file system. This option is disabled by default for security reasons.

!!! warning "Warning"

    If you turn on scheduler file system output, make sure you have configured user and folder access rights to make sure that malicious files cannot be written to your file system. The process that writes the files is the same user that runs the application server hosting JasperReports Server.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Scheduler File System Output</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/applicationContext.xml`</td>
</tr>
<tr>
<td markdown="span">Property to Update</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`enableSaveToHostFS`</td>
<td markdown="span">Set the value from `false` (the default) to `true`.<br>When true, the user interface for the scheduler displays active fields that allow the schedule creator to specify a folder in the server's file system. The scheduler will write files to this location every time it runs the schedule for this report.<br>![](../../assets/content/resources/images/js-Scheduler-Output-FileSystem.png)<br>This property also determines the scheduler's overall access to the file system. When true, any schedule configured with a file system folder will write to the file system. When false, no scheduled reports will write output to the file system (FTP and email output are not affected). However, any file system output specified in a schedule remains defined and will again trigger file system output when this property is true again.</td>
</tr>
</table>

## <a id="Removing_Report_Scheduling_Interval"></a>Removing Report Scheduling Interval Options

!!! note "Note"

    The information covered in this section only applies to jobs with simple recurrence, not calendar recurrence type.

Users can schedule reports to run at regular intervals. The default interval can be expressed in weeks, days, hours or minutes. To prevent users from scheduling frequent reports, you can limit the intervals to days or hours by editing the following configuration file:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Scheduling Interval Options</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/flows/reportJobBeans.xml`</td>
</tr>
<tr>
<td markdown="span">Section to Update</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`recurrenceIntervalUnits`</td>
<td markdown="span">Comment out the intervals you want to disable.</td>
</tr>
</table>

To remove a temporal interval, enclose the corresponding bean in comment characters. For example, to prevent users from scheduling reports at minute intervals, comment out the bean containing the `INTERVAL_MINUTE` field:

```
<!-- 
<bean class="com.jaspersoft.jasperserver.war.dto.ByteEnum">
    <property name="code">
        <util:constant static-field="com.jaspersoft.jasperserver.api.engine.scheduling.
            domain.ReportJobSimpleTrigger.INTERVAL_MINUTE"/>
    </property>
    <property name="labelMessage">
        <value>job.interval.unit.minute.label</value>
    </property>
</bean>
-->
```

## <a id="Adding_a_Holiday_Exclusion_Calendar"></a>Adding a Holiday Exclusion Calendar

The scheduler supports exclusion calendars to specify days or times when no report should be run, even if scheduled. For example, you might not want a report to run on a bank holiday when the financial data would be meaningless.

The scheduler maintains a list of named calendars, and the user interface allows the schedule creator to select a calendar whose dates will be excluded from the schedule.

Currently, the only method to define a holiday calendar is through the REST API. You can use any browser plug-in that acts as a REST client and can send PUT requests to JasperReports Server. Using such a plug-in, compose and send the following REST request (header and body) to your server:

```
PUT http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/calendars/2014FrenchHolidays
Content-Type: application/xml

<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<reportJobCalendar>
    <calendarType>holiday</calendarType>
    <description>2014 French Holidays</description>
    <excludeDays>
        <excludeDay>2014-01-01</excludeDay>
		<excludeDay>2014-04-18</excludeDay>
        <excludeDay>2014-04-21</excludeDay>
        <excludeDay>2014-05-01</excludeDay>
        <excludeDay>2014-05-08</excludeDay>
        <excludeDay>2014-05-29</excludeDay>
        <excludeDay>2014-06-09</excludeDay>
        <excludeDay>2014-07-14</excludeDay>
        <excludeDay>2014-08-15</excludeDay>
        <excludeDay>2014-11-01</excludeDay>
        <excludeDay>2014-11-11</excludeDay>
        <excludeDay>2014-12-24</excludeDay>
        <excludeDay>2014-12-25</excludeDay>
    </excludeDays>
    <timeZone>GMT+01:00</timeZone>
</reportJobCalendar>
```

For example, using the [Poster plug-in for Firefox](https://addons.mozilla.org/En-us/firefox/addon/poster/), you can submit this request as shown in the following figure. The figure also shows the successful reply from the server.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Scheduler-ConfiguringHolidayCalendar.png)
  <figcaption markdown="span">*Figure 96:* Creating a Holiday Calendar with REST Web Services</figcaption>
</figure>

Then you should see your new calendar in the list of calendars in the Schedule tab.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Scheduler-Schedule-HolidayCalendar.png)
  <figcaption markdown="span">*Figure 97:* Selecting a Custom Holiday Calendar in the Scheduler</figcaption>
</figure>

The REST API supports other types of calendars, however, the user interface lists only calendars of type `holiday`. Using the REST API, you can create and manage any number of calendars and update any schedule to use them. For more information, see the *JasperReports Server REST API Reference*.

## <a id="Changing_the_Default_Output_Folder"></a>Changing the Default Output Folder

By default, the scheduler will save the output of scheduled reports to the directory in which the report resides and scheduled dashboard exports to the `/public/Samples/Dashboards` folder. You can change this default location to another folder in the repository by editing the `applicationContext-report-scheduling.xml` configuration file on the server.

**To enable file data sources in the UI**

1. Open the file `<js-install>/WEB-INF/applicationContext-report-scheduling.xml` for editing.
2. Locate the element `<util:map id="reportJobDefaults">`.
3. Update `<entry key="scheduler.job.repositoryDestination.folderURI" value="/job_output" />` and replace `"/job_output"` with the URI for the new default folder in the repository.
4. Restart the server or redeploy the JasperReports Server web app. The new default folder appears on the **Output Options** tab when you try to schedule a report or dashboard.

## <a id="Configuring_the_Scheduler_for_Dashboards"></a>Configuring the Scheduler for Dashboards

You can configure the following property to enable the scheduler and headless browser to load the dashboard on the server side and export it.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Configuring the Scheduler for Dashboards</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.config.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`deploy.base.local.url`</td>
<td markdown="span">This property is used by scheduler and headless browsers to load the dashboard on the server side and export it.<br>!!! note "Note" You will need to set this property when the **Export** option **Detailed** is selected.<br>Set this property to the localhost URL. This URL must include the application name. For example:<br>`http://localhost:8080/jasperserver-pro`<br>Specify `http` or `https` in your URL.</td>
</tr>
</table>

## <a id="Configuring_Schedule_to_fetch_attributes"></a>Configuring the Scheduler to Fetch Attributes for Graph API

You can configure the following property to enable the scheduler to fetch attributes for Graph API.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Configuring the Scheduler to Fetch Attributes</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.quartz.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`notification.service.multiTenant.config`</td>
<td markdown="span">This property is used by scheduler to fetch attributes. This property can be set to any of the following values:<br>- `none`<br>- `tenant`<br>- `hierarchical`<br>By default, `notification.service.multiTenant.config=none`<br>If this property is set to `hierarchical`, the attribute is referred across all levels, starting from the user level. The server searches for an attribute with the given name in the following order, stopping and returning the first value that it finds:<br>- At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes.<br>- If attribute is not found at user level, the server searches at organization or tenant level. In the organization attributes of the logged-in user's organization. The server also searches in all parent organizations and creates the bean with those attributes.<br>- If attributes are not found at user and organization or tenant level, attributes are searched at the server level and create the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`none`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`tenant`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`hierarchical`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">If attribute is not found at user level, the server searches at organization or tenant level. In the organization attributes of the logged-in user's organization. The server also searches in all parent organizations and creates the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">If attributes are not found at user and organization or tenant level, attributes are searched at the server level and create the bean with those attributes.</td>
</tr>
</table>

If properties are configured for `tenant` or `hierarchical`, the system creates beans (`JavaMailSender` and `GraphServiceClient`) with tenant-specific or hierarchical-specific attributes, respectively. Else, it creates beans using the default properties configured in the `js.quartz.properties` file.

## <a id="Setting_jasperserver_config.properties_file"></a>Setting Properties in the jasperserver_config.properties File

You can set the following properties while composing emails:

|   |   |
| --- | --- |
| Property | Description |
| `graph.service.body.scheduler.template=<html><head><meta http-equiv='Content-Type' content='text/html; charset=utf-8'><title>My Page</title></head><body><p>${linkDescription} <a href='${resourceURI}'>${resourceURI}</a></p>${preamble}</body></html>` | Defines the HTML template used for composing emails with links when scheduling jobs or alerts in the scheduler using graph API. |
| `graph.service.body.scheduler.notification.template = <br/>${preamble}<br/>${jobinfo}<br/>Label = ${label}<br/>ID = ${id}<br/>Description = ${description}<br/>Status = ${status}<br/>` | Defines the template used for composing notification mails when scheduling notification using graph API. |
| `mail.service.body.scheduler.notification.template = ${preamble}${jobinfo}\nLabel = ${label}\nID = ${id}\nDescription = ${description}\nStatus = ${status}${preamble}` | Defines the template used for composing notification mails when scheduling notification using mail. |

!!! note "Note"

    The template used to composing notification mails contains placeholders for dynamic content to be added. The placeholders include `${label}, ${jobinfo}, ${id}, ${description}`, and `${status}`.

## <a id="Configuring_Schedule_to_fetch_attributes"></a>Configuring the Scheduler to Fetch Attributes for SendGrid API

You can configure the following property to enable the scheduler to fetch attributes for SendGrid API.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Configuring the Scheduler to Fetch Attributes</td>
</tr>
<tr>
<td colspan="2" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="2" markdown="span">`.../WEB-INF/js.quartz.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`notification.service.multiTenant.config`</td>
<td markdown="span">This property is used by scheduler to fetch attributes. This property can be set to any of the following values:<br>- `none`<br>- `tenant`<br>- `hierarchical`<br>By default, `notification.service.multiTenant.config=none`<br>If this property is set to `hierarchical`, the attribute is referred across all levels, starting from the user level. The server searches for the SendGrid attribute, (`sendGrid.api`) with value as the API ke,y with the given name in the following order, stopping and returning the first value that it finds:<br>- At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes.<br>- If attribute is not found at user level, the server searches at organization level. It searches in the organization attributes of the logged-in user's organization and all parent organizations and creates the bean with those attributes.<br>- If attributes are not found at user or tenant level, attributes are searched at the server level and create the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`none`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`tenant`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`hierarchical`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">If attribute is not found at user level, the server searches at organization level. It searches in the organization attributes of the logged-in user's organization and all parent organizations and creates the bean with those attributes.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">If attributes are not found at user or tenant level, attributes are searched at the server level and create the bean with those attributes.</td>
</tr>
</table>

If properties are configured per tenant level, then SendGrid API key must be defined in the profile attribute of the users belonging to that specific tenant.

!!! note "Note"

    If any of these mandatory parameters are missed, it creates beans using the default values mentioned in the `js.quartz.properties` file.
