# Configuring the Scheduler

The scheduler runs reports in the background according to a user-defined schedule (also called a job). You can configure the following aspects of the scheduler:

- Configuring the Scheduler Misfire Policy
- Configuring Scheduler Failure Notifications
- Restricting File System Output
- Removing Report Scheduling Interval Options
- Adding a Holiday Exclusion Calendar
- Changing the Default Output Folder
- Configuring the Scheduler for Dashboards
- Configuring the Scheduler to Fetch Attributes
- Setting Properties in the jasperserver_config.properties File

## Configuring the Scheduler Misfire Policy

A scheduler misfire occurs when the scheduler cannot run a report at the designated time, for example because JasperReports Server is offline, its database is offline, or the number of threads is limited. In this case, you can configure the behavior of the scheduler to retry the report or skip the scheduled run.

You can set a different misfire policy for each kind of job schedule: single job, repeating job, and calendar job. Misfire policies are defined in the Quartz Scheduler documentation and other online resources:

[https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-05.html](https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-05.html)

[https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-06.html](https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/tutorial-lesson-06.html)

[https://nurkiewicz.com/2012/04/quartz-scheduler-misfire-instructions.html](https://nurkiewicz.com/2012/04/quartz-scheduler-misfire-instructions.html)

| Configuring Scheduler Misfire Policy |   |   |
|---|---|---|
| Configuration File |   |   |
| <code>.../WEB-INF/js.quartz.properties</code> |   |   |
| Property | Description |   |
| <code>report.quartz.misfirepolicy.singlesimplejob</code> | Sets the misfire policy for single jobs to one of the following:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_NOW`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY` |   |
|   | **•** | <code>SMART&#95;POLICY</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;FIRE&#95;NOW</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;IGNORE&#95;MISFIRE&#95;POLICY</code> |
| <code>report.quartz.misfirepolicy.repeatingsimplejob</code> | Sets the misfire policy for repeating jobs to one of the following values:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_NOW`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NEXT_WITH_EXISTING_COUNT`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_EXISTING_REPEAT_COUNT`<br>- `MISFIRE_INSTRUCTION_RESCHEDULE_NOW_WITH_REMAINING_REPEAT_COUNT` |   |
|   | **•** | <code>SMART&#95;POLICY</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;FIRE&#95;NOW</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;IGNORE&#95;MISFIRE&#95;POLICY</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;RESCHEDULE&#95;NEXT&#95;WITH&#95;EXISTING&#95;COUNT</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;RESCHEDULE&#95;NOW&#95;WITH&#95;EXISTING&#95;REPEAT&#95;COUNT</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;RESCHEDULE&#95;NOW&#95;WITH&#95;REMAINING&#95;REPEAT&#95;COUNT</code> |
| <code>report.quartz.misfirepolicy.calendarjob</code> | Sets the misfire policy for jobs with calendar recursion to one of the following values:<br>- `SMART_POLICY`<br>- `MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`<br>- `MISFIRE_INSTRUCTION_FIRE_ONCE_NOW`<br>- `MISFIRE_INSTRUCTION_DO_NOTHING` |   |
|   | **•** | <code>SMART&#95;POLICY</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;IGNORE&#95;MISFIRE&#95;POLICY</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;FIRE&#95;ONCE&#95;NOW</code> |
|   | **•** | <code>MISFIRE&#95;INSTRUCTION&#95;DO&#95;NOTHING</code> |

When importing scheduled jobs, all calendar jobs with misfired triggers are re-executed. This results in unwanted and unplanned executions. This can be overcome by changing the Misfire policy on the server. But, that will impact all other jobs along with the calendar trigger.

To avoid changing the misfire policy globally for all jobs with trigger, two new properties `calenderTrigger.resetStartTimeOnImport` and `simpleTrigger.resetStartTimeOnImport` are added in the `js.quartz.properties` file. The new properties skip firing calendar jobs right after import, and job is executed at the next trigger (calendar or simple) time.

| Configuring Scheduler Misfire Policy |   |
|---|---|
| Configuration File |   |
| <code>.../WEB-INF/js.quartz.properties</code> |   |
| Property | Description |
| <code>calenderTrigger.resetStartTimeOnImport</code> | By default, <code>calenderTrigger.resetStartTimeOnImport=false</code>. If set to <code>true</code>, then while importing the job, start time is recalculated to the import time. And, the job execution starts in the future based on the condition set in calendar trigger. |
| <code>simpleTrigger.resetStartTimeOnImport</code> | By defaults, <code>simpleTrigger.resetStartTimeOnImport=false</code>. If set to <code>true</code>, then job start time is refreshed to current time.<br>!!! note<br>    For old jobs with simple triggers that were completed, but remained in the system, the jobs are executed again because the start time recalculated to the current time. |
| ![](../images/note-icon-ns-e85f88.png) | For old jobs with simple triggers that were completed, but remained in the system, the jobs are executed again because the start time recalculated to the current time. |

## Configuring Scheduler Failure Notifications

By default, if a scheduled report runs but causes an error, the scheduler sends an email to the schedule owner and to all JasperReports Server administrators in the same organization. This is in addition to any failure notification addresses specified on the **Notifications** tab of the scheduler wizard. To receive these scheduler failure alerts, administrators must have valid email addresses defined in their user accounts.

You can also configure the scheduler to send failure notifications to different users based on roles, or turn off failure notifications.

| Configuring Scheduler Failure Notifications |   |   |
|---|---|---|
| Configuration File |   |   |
| .../WEB-INF/applicationContext-report-scheduling.xml |   |   |
| Entry Key | Bean | Description |
| <code>administratorRole</code> | <code>quartzScheduler</code> | This setting determines the role to which the scheduler failure notifications will be sent. All users in the organization with this role and a valid email address defined in their user profile will receive the email notification. By default, this setting is <code>ROLE&#95;ADMINISTRATOR</code>. |
| <code>disableSendingAlertToAdmin</code> | <code>quartzScheduler</code> | Disables or allows failure notifications to be sent to the role in the previous setting. By default, this setting is <code>false</code>, meaning that notifications are sent. Set this value to <code>true</code> to disable scheduler failure notifications being sent to administrators (or the role defined above). |
| <code>disableSendingAlertToOwner</code> | <code>quartzScheduler</code> | Disables or allows failure notifications to be sent to the schedule owner. By default, this setting is <code>false</code>, meaning that notifications are sent. Set this value to <code>true</code> to disable scheduler failure notifications to the schedule owner. |

## Restricting File System Output

The scheduler outputs reports through several channels. Most reports are emailed, but reports can also be written to FTP folders. You can also configure the scheduler to write reports to the server's local file system. This option is disabled by default for security reasons.

!!! warning
    If you turn on scheduler file system output, make sure you have configured user and folder access rights to make sure that malicious files cannot be written to your file system. The process that writes the files is the same user that runs the application server hosting JasperReports Server.

| Scheduler File System Output |   |
|---|---|
| Configuration File |   |
| .../WEB-INF/applicationContext.xml |   |
| Property to Update | Description |
| <code>enableSaveToHostFS</code> | Set the value from <code>&quot;false&quot;</code> (the default) to <code>&quot;true&quot;</code>.<br>When true, the user interface for the scheduler displays active fields that allow the schedule creator to specify a folder in the server's file system. The scheduler will write files to this location every time it runs the schedule for this report.<br>![](../images/js-scheduler-output-filesystem-c170d7.png)<br>This property also determines the scheduler's overall access to the file system. When true, any schedule configured with a file system folder will write to the file system. When false, no scheduled reports will write output to the file system (FTP and email output are not affected). However, any file system output specified in a schedule remains defined and will again trigger file system output when this property is true again. |

## Removing Report Scheduling Interval Options

**Note**: The information covered in this section only applies to jobs with simple recurrence, not calendar recurrence type.

Users can schedule reports to run at regular intervals. The default interval can be expressed in weeks, days, hours or minutes. To prevent users from scheduling frequent reports, you can limit the intervals to days or hours by editing the following configuration file:

| Scheduling Interval Options |   |
|---|---|
| Configuration File |   |
| .../WEB-INF/flows/reportJobBeans.xml |   |
| Section to Update | Description |
| <code>recurrenceIntervalUnits</code> | Comment out the intervals you want to disable. |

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

## Adding a Holiday Exclusion Calendar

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

![](../images/js-scheduler-configuringholidaycalendar-0e85c6.png)

*Figure 97: Creating a Holiday Calendar with REST Web Services*

Then you should see your new calendar in the list of calendars in the Schedule tab.

![](../images/js-scheduler-schedule-holidaycalendar-4a9c9c.png)

*Figure 98: Selecting a Custom Holiday Calendar in the Scheduler*

The REST API supports other types of calendars, however, the user interface lists only calendars of type `holiday`. Using the REST API, you can create and manage any number of calendars and update any schedule to use them. For more information, see the *JasperReports Server REST API Reference*.

## Changing the Default Output Folder

By default, the scheduler will save the output of scheduled reports to the directory in which the report resides and scheduled dashboard exports to the /public/Samples/Dashboards folder. You can change this default location to another folder in the repository by editing the applicationContext-report-scheduling.xml configuration file on the server.

**To enable file data sources in the UI**

1. Open the file &lt;js-install&gt;/WEB-INF/applicationContext-report-scheduling.xml for editing.
2. Locate the element `<util:map id="reportJobDefaults">`.
3. Update `<entry key="scheduler.job.repositoryDestination.folderURI" value="/job_output" />` and replace `"/job_output"` with the URI for the new default folder in the repository.
4. Restart the server or redeploy the JasperReports Server web app. The new default folder appears on the Output Options tab when you try to schedule a report or dashboard.

## Configuring the Scheduler for Dashboards

You can configure the following property to enable the scheduler and headless browser to load the dashboard on the server side and export it.

| Configuring the Scheduler for Dashboards |   |
|---|---|
| Configuration File |   |
| .../WEB-INF/js.config.properties |   |
| Property | Description |
| <code>deploy.base.local.url</code> | This property is used by scheduler and headless browsers to load the dashboard on the server side and export it.<br>**Note**: You will need to set this property when the **Export** option "detailed" is selected.<br>Set this property to the localhost URL. This URL must include the application name. For example:<br><code>http://localhost:8080/jasperserver-pro</code><br>Specify <code>http</code> or <code>https</code> in your URL. |

## Configuring the Scheduler to Fetch Attributes

You can configure the following property to enable the scheduler to fetch attributes.

| Configuring the Scheduler to Fetch Attributes |   |   |
|---|---|---|
| Configuration File |   |   |
| .../WEB-INF/js.quartz.properties |   |   |
| Property | Description |   |
| <code>notification.service.multiTenant.config</code> | This property is used by scheduler to fetch attributes. This property can be set to any of the following values:<br>- `none`<br>- `tenant`<br>- `hierarchical`<br>By default, <code>notification.service.multiTenant.config=none</code><br>If this property is set to <code>hierarchical</code>, the attribute is referred across all levels, starting from the user level. The server searches for an attribute with the given name in the following order, stopping and returning the first value that it finds:<br>- At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes.<br>- If attribute is not found at user level, the server searches at organization or tenant level. in the organization attributes of the logged-in user's organization. The server also searches in all parent organizations and creates the bean with those attributes.<br>- If attributes are not found at user and organization or tenant level, attributes are searched at the server level and create the bean with those attributes. |   |
|   | **•** | <code>none</code> |
|   | **•** | <code>tenant</code> |
|   | **•** | <code>hierarchical</code> |
|   | **•** | At the user level, the server searches the attributes of the logged-in user and creates the bean with those attributes. |
|   | **•** | If attribute is not found at user level, the server searches at organization or tenant level. in the organization attributes of the logged-in user's organization. The server also searches in all parent organizations and creates the bean with those attributes. |
|   | **•** | If attributes are not found at user and organization or tenant level, attributes are searched at the server level and create the bean with those attributes. |

If properties are configured for `tenant` or `hierarchical`, the system creates beans (`JavaMailSender` and `GraphServiceClient`) with tenant-specific or hierarchical-specific attributes, respectively. Else, it creates beans using the default properties configured in the `js.quartz.properties` file.

## Setting Properties in the jasperserver_config.properties File

You can set the following properties while composing emails:

| Property | Description |
|---|---|
| <code>graph.service.body.scheduler.template=&lt;html&gt;&lt;head&gt;&lt;meta http-equiv=&#x27;Content-Type&#x27; content=&#x27;text/html; charset=utf-8&#x27;&gt;&lt;title&gt;My Page&lt;/title&gt;&lt;/head&gt;&lt;body&gt;&lt;p&gt;&#36;{linkDescription} &lt;a href=&#x27;&#36;{resourceURI}&#x27;&gt;&#36;{resourceURI}&lt;/a&gt;&lt;/p&gt;&#36;{preamble}&lt;/body&gt;&lt;/html&gt;</code> | Defines the HTML template used for composing emails with links when scheduling jobs or alerts in the scheduler using graph API. |
| <code>graph.service.body.scheduler.notification.template = &lt;br/&gt;&#36;{preamble}&lt;br/&gt;&#36;{jobinfo}&lt;br/&gt;Label = &#36;{label}&lt;br/&gt;ID = &#36;{id}&lt;br/&gt;Description = &#36;{description}&lt;br/&gt;Status = &#36;{status}&lt;br/&gt;</code> | Defines the template used for composing notification mails when scheduling notification using graph API. |
| <code>mail.service.body.scheduler.notification.template = &#36;{preamble}&#36;{jobinfo}&#92;nLabel = &#36;{label}&#92;nID = &#36;{id}&#92;nDescription = &#36;{description}&#92;nStatus = &#36;{status}&#36;{preamble}</code> | Defines the template used for composing notification mails when scheduling notification using mail. |
| !!! note<br>    The template used to composing notification mails contains placeholders for dynamic content to be added. The placeholders include `${label}, ${jobinfo}, ${id}, ${description}`, and `${status}`. |   |
|   | The template used to composing notification mails contains placeholders for dynamic content to be added. The placeholders include <code>&#36;{label}, &#36;{jobinfo}, &#36;{id}, &#36;{description}</code>, and <code>&#36;{status}</code>. |
