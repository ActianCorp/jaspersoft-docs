---
title: "The jobs Service"
---

# The jobs Service

The `rest_v2/jobs` service provides the interface to schedule reports and dashboards and manage those schedules. When a user schedules a report or dashboard to run at a given time and with a given recurrence, the server stores this information in a job. There can be any number of jobs for any number of reports and dashboards, all created by different users. As with the server's user interface, the jobs service only manages jobs that are active, which means they have a trigger that is still pending in the future. Jobs that have finished and are no longer active are never listed or returned.

Within the job, the trigger determines when it will run. A trigger is said to fire when it reaches its scheduled time, and when it does, the server generates the output associated with the job. Various other properties define the filename of the output and where it is stored, emailed, or both. For example, you can define a job to run every Monday at 6 AM, except on company holidays, to generate a report in both PDF and Excel output and have the files written to the repository with sequential filenames, with links to the output emailed to a list of recipients, and any errors emailed to administrators.

The jobs service also uses exclusion calendars that can be defined in [The jobs calendars Service](jobscalendars.md).

This chapter includes the following sections:

- [Searching for Jobs](#Searching_for_Jobs)
- [Viewing a Job Definition](#Viewing_a_Job_Definition)
- [The job Descriptor](#The_job_Descriptor)
- [Creating a Job](#Creating_a_Job)
- [Viewing Job Status](#Viewing_Job_Status)
- [Modifying a Job](#Modifying_a_Job)
- [Pausing Jobs](#Pausing_Jobs)
- [Resuming Jobs](#Resuming_Jobs)
- [Restarting Failed Jobs](#Restarting_Failed_Jobs)
- [Deleting Jobs](#Deleting_Jobs)
- [Storing Additional Job Properties](#Storing_Additional_Job_Properties)

## <a id="Searching_for_Jobs"></a>Searching for Jobs

The GET method of the jobs service has multiple arguments to search for jobs in several ways. The credentials used for authentication determine the scope of the search: an ordinary user can search all of his or her own jobs, an organization admin (`jasperadmin`) can search all jobs in his or her organization, and the system admin (`superuser`) can search all jobs on the server. This method only returns active jobs that still have a pending trigger or are still running after their last trigger.

When used without any arguments, this method returns all scheduled jobs for any scheduled report, report option, or dashboard within the scope of the user. The various arguments let you search for jobs on a specific report or dashboard, or find all jobs created by a given user (with administrator credentials). You can also do a string search on the label, or do an advanced search such as by output type or email address. If you want to handle large numbers of results, you can control the pagination and sorting order of the reply.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`label?`</td>
<td markdown="span">string</td>
<td colspan="2" markdown="span">Performs a case-insensitive string search for this value anywhere within the label property of every job.</td>
</tr>
<tr>
<td markdown="span">`owner?`</td>
<td markdown="span">string</td>
<td colspan="2" markdown="span">The name of the user who scheduled the report, if necessary in the format &lt;username>%7C&lt;organization> (%7C is the | character).</td>
</tr>
<tr>
<td markdown="span">`reportUnitURI?`</td>
<td markdown="span">`/path/to/report`</td>
<td colspan="2" markdown="span">Optional URI (repository path) of a report, report option, or dashboard to list all of its jobs. You may need to encode the / characters in the URI with `%2F`. When specified, the results are only for the given resource.</td>
</tr>
<tr>
<td markdown="span">`example?`</td>
<td markdown="span">JSON `jobModel`</td>
<td colspan="2" markdown="span">Searches for jobs that match the JSON `jobModel`, which is a fragment of a job descriptor containing one or more properties to be matched. This argument lets you search for any parameter of the job descriptor, for example the trigger, exclusion calendar, output format, recipient email, or FTP output. Because the JSON fragment appears as an argument in the URL, it must be properly URL-encoded (percent-encoded) as shown in the example below.</td>
</tr>
<tr>
<td markdown="span">`limit?`</td>
<td markdown="span">integer</td>
<td colspan="2" markdown="span">Specifies the number of `jobsummary` descriptors in the results. The default is -1 for no limit and thus all results are returned. When used with the offset parameter, it can be used to implement pagination of results.</td>
</tr>
<tr>
<td markdown="span">`offset?`</td>
<td markdown="span">integer</td>
<td colspan="2" markdown="span">Specifies the index of the first `jobsummary` to be returned. When used with the limit parameter, it can be used to implement pagination.</td>
</tr>
<tr>
<td markdown="span">`sortType?`</td>
<td markdown="span"> </td>
<td colspan="2" markdown="span">Possible values are: `NONE`, `SORTBY_JOBID`, `SORTBY_JOBNAME`, `SORTBY_REPORTURI`, `SORTBY_REPORTNAME`, `SORTBY_REPORTFOLDER`, `SORTBY_OWNER`, `SORTBY_STATUS`, `SORTBY_LASTRUN`, `SORTBY_NEXTRUN`</td>
</tr>
<tr>
<td markdown="span">`isAscending?`</td>
<td markdown="span">true / false</td>
<td colspan="2" markdown="span">Determines the sort order: ascending if true, descending if false or omitted. This has no effect when `sortType` is not specified.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml`<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains an array or list of `jobsummary` descriptors that match the search criteria, as shown in the examples below.</td>
<td markdown="span">204 No Content - When no matching job is found in the server. After a job finishes running its last triggered instance, it no longer shows up in search results.</td>
</tr>
</table>

For example, if your application wants to request all the jobs for a given report, it would send the following URL (%2F is the / character):

```
GET http://example.com:8090/jasperserver-pro/rest_v2/jobs?reportUnitURI=%2Freports%2FAllAccounts
```

In the response from the server, the jobs are described in a `jobsummary` element such as the following example. The `jobsummary` contains a small subset of the properties of the job descriptor as well as the complete state descriptor:

```
JSON: {
        "jobsummary": [
          {
            "id": 1898,
            "version": 0,
            "reportUnitURI": "/reports/AllAccounts",
            "label": "SampleJobName",
            "description": "Accounts Sample Job",
            "owner": "jasperadmin|organization_1",
            "reportLabel": "Accounts Report",
            "state": {
              "previousFireTime": null,
              "nextFireTime": "2022-03-15T00:00:00+03:00",
              "value": "NORMAL"
            }
          },
          ...
        ]
      }

XML:  <jobs>
          <jobsummary>
              <id>1898</id>
              <label>SampleJobName</label>
              <description>Accounts Sample Job</description>
              <reportUnitURI>/reports/AllAccounts</reportUnitURI>
              <reportLabel>Accounts Report</reportLabel>
              <state>
                  <nextFireTime>2022-03-15T00:00:00+03:00</nextFireTime>
                  <value>NORMAL</value>
              </state>
              <owner>jasperadmin|organization_1</owner>
              <version>0</version>
          </jobsummary>
          ...
      </jobs>
```

The `example` parameter lets you specify a search of any property in the job descriptor, such as output formats. You can specify any property in the job descriptor or in any of its nested structures. Some properties may be specified in both the `example` parameter and in a dedicated parameter, for example label. In that case, the search specified in the `example` parameter takes precedence.

For example, you can search for all jobs that specify an output format of PDF. The JSON `jobModel` to specify this property is:

```
{"outputFormat":"PDF"}
```

And the corresponding URI with proper encoding is:

```
http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs?example=%7b%22outputFormat%22%3a%22PDF%22%7d
```

## <a id="Viewing_a_Job_Definition"></a>Viewing a Job Definition

After searching and finding the ID of a job that is still active, use the GET method with that specific job ID to retrieve its detailed information.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/<jobID>/`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/job+xml`<br>`accept: application/job+json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains a descriptor with all details about the job.</td>
<td markdown="span">404 Not Found - When the specified job is not found in the server. After a job finishes running its last triggered instance, it is no longer active and its ID will return this error.</td>
</tr>
</table>

The GET method returns a descriptor that fully describes all the aspects of a scheduled job, such as recurrence, parameters, output, email notifications, and alerts, if any. All properties are included, many of which may be null if not set for the chosen job. For more information, see [The job Descriptor](#The_job_Descriptor).

JSON:

```
{
    "id": 1906,
    "version": 0,
    "username": "jasperadmin|organization_1",
    "label": "Daily Report",
    "description": "Sample desctiption",
    "creationDate": "2019-04-21T14:52:04.955+03:00",
    "outputFormats": {
        "outputFormat": ["XLS",
        "PDF"]
    }

    "trigger": {
        "simpleTrigger": {
            "id": 0,
            "version": 0,
            "timezone": "America/Los_Angeles",
            "calendarName": null,
            "startType": 2,
            "startDate": "2019-04-21 10:00",
            "endDate": null,
            "misfireInstruction": 0,
            "occurrenceCount": 1,
            "recurrenceInterval": 1,
            "recurrenceIntervalUnit": "DAY"
        }
    },

    "source": {
        "reportUnitURI": "/adhoc/topics/Cascading_multi_select_topic",
        "parameters": {
            "parameterValues": {
                "Country_multi_select": ["Mexico"],
                "Cascading_name_single_select": ["Chin-Lovell Engineering Associates"],
                "Cascading_state_multi_select": ["DF","Jalisco","Mexico"]
            }
        }
    },

    "alert": {
        "id": 0,
        "version": -1,
        "recipient": "OWNER_AND_ADMIN",
        "toAddresses": {
            "address": []
        },
        "jobState": "FAIL_ONLY",
        "messageText": null,
        "messageTextWhenJobFails": null,
        "subject": null,
        "includingStackTrace": true,
        "includingReportJobInfo": true
    },

    "baseOutputFilename": "Cascading_multi_select_report",
    "outputLocale": null,
    "mailNotification": null,
    "outputTimeZone": null,
    "repositoryDestination": {
        "id": 0,
        "version": -1,
        "folderURI": "/temp",
        "sequentialFilenames": false,
        "overwriteFiles": false,
        "outputDescription": null,
        "timestampPattern": null,
        "saveToRepository": true,
        "defaultReportOutputFolderURI": null,
        "usingDefaultReportOutputFolderURI": false,
        "outputLocalFolder": null,
        "outputFTPInfo": {
            "userName": "anonymous",
            "password": null,
            "folderPath": null,
            "serverName": null,
            "type": "ftps",
            "protocol": null,
            "port": 990,
            "implicit": true,
            "pbsz": 0,
            "prot": null
        }
    },
}
```

XML:

```
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<clientJob>
    <creationDate>2019-04-21T13:38:09.759+02:00</creationDate>
    <id>5484</id>
    <label>test</label>
    <username>superuser</username>
    <version>0</version>
    <outputFormats>
        <outputFormat>PDF</outputFormat>
    </outputFormats>
    
    <simpleTrigger>
        <id>5482</id>
        <misfireInstruction>0</misfireInstruction>
        <startDate>2019-04-21 10:00</startDate>
        <startType>2</startType>
        <timezone>Europe/Helsinki</timezone>
        <version>0</version>
        <occurrenceCount>1</occurrenceCount>
        <recurrenceInterval>1</recurrenceInterval>
        <recurrenceIntervalUnit>DAY</recurrenceIntervalUnit>
    </simpleTrigger>
    
    <source>
        <parameters>
            <parameterValues>
                <entry>
                    <key>Country_multi_select</key>
<value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="collection">
    <item xmlns:xs="http://www.w3.org/2001/XMLSchema" xsi:type="xs:string">Mexico</item>
</value>
                </entry>
                <entry>
                    <key>Cascading_name_single_select</key>
<value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="collection">
    <item xmlns:xs="http://www.w3.org/2001/XMLSchema" xsi:type="xs:string">Chin-Lovell Engineering Associates</item>
</value>
                </entry>
                <entry>
                    <key>Cascading_state_multi_select</key>
<value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="collection">
    <item xmlns:xs="http://www.w3.org/2001/XMLSchema" xsi:type="xs:string">DF</item>
    <item xmlns:xs="http://www.w3.org/2001/XMLSchema" xsi:type="xs:string">Jalisco</item>
    <item xmlns:xs="http://www.w3.org/2001/XMLSchema" xsi:type="xs:string">Mexico</item>
</value>
                </entry>
            </parameterValues>
        </parameters>
        <reportUnitURI>/organizations/organization_1/adhoc/topics/Cascading_multi_select_topic<
         /reportUnitURI>
    </source>
    
    <outputTimeZone>Europe/Helsinki</outputTimeZone>
    <baseOutputFilename>Cascading_multi_select_topic</baseOutputFilename>
    <repositoryDestination>
        <folderURI>/organizations/organization_1/adhoc/topics</folderURI>
        <id>5483</id>
        <outputFTPInfo>
            <implicit>true</implicit>
            <password/>
            <pbsz>0</pbsz>
            <port>21</port>
            <type>ftp</type>
            <userName>anonymous</userName>
        </outputFTPInfo>
        <overwriteFiles>true</overwriteFiles>
        <saveToRepository>true</saveToRepository>
        <sequentialFilenames>false</sequentialFilenames>
        <usingDefaultReportOutputFolderURI>false</usingDefaultReportOutputFolderURI>
        <version>-1</version>
    </repositoryDestination>
</clientJob>
```

## <a id="The_job_Descriptor"></a>The job Descriptor

The `job` descriptor is a complex data object with nested containers for the various properties that define a scheduled job. The `job` descriptor is both the output of the GET method to view job details and, with slightly different content, the input of the PUT and POST methods to create and modify jobs.

The properties of the `job` descriptor are defined in the following sections:

- [General Properties of a Job](#General_Properties_of_a_Job), such as label and description, but also the output formats and base filename.
- [Source and Input Controls](#Source_and_Input_Controls) includes the repository URL of the report, report option, or dashboard, and any input controls.
- [Simple Trigger](#Simple_Trigger) defines interval-based repetition of the job for a given number of occurrences.
- [Calendar Trigger](#Calendar_Trigger) runs at specific time on specific days of the week or days of the month.
- [Job Output Properties](#Job_Output_Properties) define the file name and locations where output files are written.
- [FTP Output](#FTP_Output) defines whether the output files are written to a remote server.
- [Job Output Email](#Job_Output_Email) defines the recipients for successful output files.
- [Job Status Email](#Job_Status_Email) defines the recipients for success or error messages.

When submitting a `job` descriptor to create or modify a job schedule, not all properties are needed. In the following tables, each property is one of the following:

- **Required** - This property must have a value for input to define a valid job.
- **Optional** - This property may be omitted on input, either because it is nullable, or because the server assigns a default value. The behavior is explained in the property description.
- **Conditional** - The property may be required or optional depending on other property values. The behavior is explained in the property description.
- **Ignored** - This property is for internal usage or output only, and the server ignores any value on input. Good practice is to omit these properties from your input.

### <a id="General_Properties_of_a_Job"></a>General Properties of a Job

A valid `job` descriptor contains the following properties:

| Property (as input) | Description |
| --- | --- |
| `creationDate` <br>(ignored) | The time and date that the job was first created, managed internally by the server. |
| `id` (ignored) | The ID of the job assigned by the server. Use this ID to read, modify, or delete the job. |
| `version` (ignored) | An internal version number that has no outside use. |
| `username` <br>(ignored) | The owner and creator of this job, including the organization name. Note that only administrators can view other users' jobs. |
| `label` <br>(required) | A name for the job, like the label of a resource in the repository. |
| `description` <br>(optional) | A description string for the job, which often describes the trigger and chosen output. |
| `exportType` <br>(optional) | The default value is `DEFAULT`, and for scheduling a report no other value is accepted. In a schedule for a dashboard, `DEFAULT` indicates that the output will be a screenshot in the chosen format, for example an image in a Word file. When this is set to `DASHBOARD_DETAILED` for a dashboard schedule, the dashlets are exported as individual reports sequentially into the same file. Not all output formats are available depending on the value of `exportType` (see next property). |
| `outputFormats` <br> `outputFormat`<br>(required) | Contains a list of output formats, each to be generated in a separate output file when the job is triggered. The possible values depend on the resource and the `exportType` above:<br>- Report (`exportType="DEFAULT"` is required): `CSV, DATA_CSV, DOCX, HTML, ODS, ODT, PDF, PPTX, RTF, XLSX, XLSX_NOPAG, DATA_XLSX`<br>- Dashboard with `exportType="DEFAULT"`: `DOCX, ODT, PDF, PNG, PPTX`<br>- Dashboard with `exportType="DASHBOARD_DETAILED"`: `CSV, DOCX, ODS, ODT, PDF, PPTX, RTF, XLSX`<br>The XLS and XLS_NOPAG (Excel 2003) output formats are deprecated. You can use XLSX and XLSX_NOPAG (Excel 2016) instead. Older jobs that are still running a request for XLS or XLS_NOPAG outputs, generate output in the XLSX or XLSX_NOPAG format. |
| `outputTimeZone` <br>(optional) | The time zone to use when running the report or dashboard, for example "America/Los_Angeles". By default, the scheduler runs the report or dashboard using the server's default time zone. The time zone names are those supported by `java.time.ZoneID`, which are defined in the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).<br>The trigger time zone and the output time zone have different purposes, even if they are often set to the same value. The trigger time zone determines when the job will run, whereas the output time zone affects anytime or date calculations in the report or dashboard. The time zone specified in a data source also affects times and dates in the output. |
| `outputLocale` <br>(optional) | The locale to use when running the report or dashboard, if it is based on a domain with locales defined. By default, the scheduler runs the report or dashboard using the server's default locale. If the report or dashboard is not based on a domain with locales, this value has no effect. Use a Java locale string that is also defined in your domain, for example `fr` (French) or `fr_CA` (French from Canada). |
| `baseOutputFilename` <br>(required) | The basename of the file for the generated report output. Each output format appends its corresponding file extension to this name. This name may also have a time stamp appended as specified in [Job Output Properties](#Job_Output_Properties). This final output name is then used in all locations where the file is saved: repository, file system, FTP, and email attachment. |
| `source` <br>(required) | A container for the properties that define the repository URI of the report, report option, or dashboard and its input controls. See [Source and Input Controls](#Source_and_Input_Controls). |
| `trigger` <br>(required) | A container for one of the triggers specified in [Simple Trigger](#Simple_Trigger) or [Calendar Trigger](#Calendar_Trigger). The trigger determines how often the job runs and the date and time at which it runs. |
| `repositoryDestination` <br>(optional) | A container for properties that define the folders and filenames for the output files that are generated each time a scheduled job runs successfully. Its properties are defined in [Job Output Properties](#Job_Output_Properties) and the optional [FTP Output](#FTP_Output). |
| `mailNotification` <br>(optional) | A container for properties that define email recipients when a job runs successfully. You can customize the contents of the email and whether the report output files are sent as attachments or links. For more information, see [Job Output Email](#Job_Output_Email). |
| `alert` <br>(optional) | A container for properties that define email recipients for job success and errors. For more information, see [Job Status Email](#Job_Status_Email). |

### <a id="Source_and_Input_Controls"></a>Source and Input Controls

The source is the report, report option, or dashboard being scheduled by the job, along with any required input controls.

<table markdown="1">
<tr>
<th markdown="span">Property (as input)</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`source` <br>(required)</td>
<td markdown="span">A container for the following properties.</td>
</tr>
<tr>
<td markdown="span">`reportUnitURI` <br>(required)</td>
<td markdown="span">A mandatory property that defines the repository URI of the report, report option, or dashboard to run for this job. The repository URI is relative to the scope of the user credentials used to authenticate the REST call.</td>
</tr>
<tr>
<td markdown="span">`referenceHeight` <br>(optional)</td>
<td rowspan="2" markdown="span">When scheduling a dashboard, the default output is a screenshot and these properties specify the dimensions in pixels of the dashboard canvas. The images in the output have these dimensions, even inside another format such as PDF. The default size is 1280 width by 800 height.</td>
</tr>
<tr>
<td markdown="span">`referenceWidth` <br>(optional)</td>
</tr>
<tr>
<td markdown="span">`parametersparameterValues` <br>(conditional)</td>
<td markdown="span">A container for the input controls (filters) for this job. Every required input control in the report or dashboard must have an XML `entry` or JSON list item within `parameterValues`. If there are no input controls, this property can be omitted. See the examples in [Creating a Job](#Creating_a_Job) for the syntax of these properties in JSON and XML.</td>
</tr>
</table>

### <a id="Simple_Trigger"></a>Simple Trigger

The following properties define the recurrence pattern for a simple trigger.

| Property (as input) | Description |
| --- | --- |
| `simpleTrigger` <br>(conditional) | A container for the following properties, itself contained in a required `trigger`. For input, you must specify either the `simpleTrigger` or the `calendarTrigger`. |
| `id` (ignored) | An internal ID of the simple trigger that has no outside use. |
| `version` (ignored) | An internal version number that has no outside use. |
| `timezone` <br>(optional) | The timezone for all dates and times used by the trigger, for example `"America/Los_Angeles"`. By default, the trigger uses the same time zone as the server. The time zone names are those supported by `java.time.ZoneID`, which are defined in the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |
| `startType` <br>(optional) | Determines when the job becomes active and sets the base time at which recurrence starts. Supported values:<br>`START_TYPE_NOW` - The job starts immediately, and the trigger fires right away. This is the default value when this property is omitted.<br>`START_TYPE_SCHEDULE` - The job starts at the `startDate`, at which time it fires. |
| `startDate` <br>(conditional) | The date and time at which the job will start, required when `startType=START_TYPE_SCHEDULE`. The simple trigger fires at this time, and it begins its recurrence at this time. The format is "yyyy-MM-dd HH:mm" and the timezone property is applied. |
| `endDate` <br>(optional) | The date and time at which the job will stop. The trigger will not fire after this time, even if any occurrences remain, unless a misfire occurs and the misfire policy allows it. The format is "yyyy-MM-dd HH:mm" and the timezone property is applied. |
| `occurrenceCount` <br>(required) | An integer that defines how many times the trigger fires, provided the recurrence intervals happen before the `endDate`. |
| `recurrenceInterval` <br>(required) | The time interval between firings of the trigger, with the interval unit provided in the next property. |
| `recurrenceIntervalUnit` <br>(required) | The unit of time for the recurrence interval. Supported values: `MINUTE`, `HOUR`, `DAY`, or `WEEK`. For units greater than `MINUTE`, the `startType` and `startDate` determine the basis for recurrence. For example, if the trigger fires immediately and recurs every 2 days, then it fires at the current time on the subsequent days. |
| `calendarName` <br>(optional) | The name of a previously defined exclusion calendar. An exclusion calendar defines a set of dates or times when the job does not run, for example a list of holidays. You can update the exclusion calendar without changing the job. For information about creating and modifying exclusion calendars, see [The jobs calendars Service](jobscalendars.md). |
| `misfireInstruction` <br>(optional) | An integer value that defines the behavior if the trigger did not fire when scheduled. The values of `misfireInstruction` are described in the next table. A misfire occurs if JasperReports Server or its Quartz scheduler component is offline when a trigger was supposed to happen and run a job. It can also occur if all threads of the scheduler are busy and the job cannot run when the trigger should fire. When the scheduler restarts or a thread becomes available again, it checks for any triggers that did not fire on time and takes action based on the `misfireInstruction`. The misfire instruction does not apply if the trigger fires normally but the report encounters an error. The default value is 0 when this property is omitted. |

Choose a misfire policy based on how frequently your job runs and how critical it is. For example, an outage may last one to two hours, and if a daily report is critical, you may want it to run as soon as the scheduler is able. However, if a report runs every hour, you may want to ignore missed reports and wait for the next report at the scheduled time. Note that different policies may have the same effect depending on how the trigger is defined, but also the same policy may have different effects on different trigger types.

| misfireInstruction | Description for Simple Triggers |
| --- | --- |
| 0 (default) | No instruction (same behavior as option -1 below). Does not trigger the job that misfired, and takes no action. Because the trigger did not fire, the number of occurrences is not decremented. This is the default behavior if no `misfireInstruction` is defined. The trigger will fire the next time according to the recurrence value and unit, as if the misfire had fired at the proper time. |
| -1 | Ignore misfire policy. Instructs the scheduler that the trigger will never be evaluated for a misfire situation, and that the scheduler will simply try to fire it as soon as it can, and then update the trigger as if it had fired at the proper time. This value has the same effect as 0: take no action and do not change the number of occurrences. |
| -999 | Called the smart policy. Instructs the scheduler that on a misfire situation, the custom `updateAfterMisfire` method is called on the trigger to determine the misfire action. In this case, you must define and enable a custom trigger class on the server(this is beyond the scope of this documentation). |
| 1 | Run now: Instructs the scheduler to trigger now, which is the time the misfire is detected. If the outage covers several trigger times, they will each have a misfire, and with this value, they will each run now. |
| 2 | Instructs the scheduler that on a misfire situation, the SimpleTrigger is rescheduled to 'now' (even if the associated calendar excludes 'now') with the repeat count left as-is. This does obey the trigger end-time, so if 'now' is after the end-time, the trigger will not fire. |
| 3 | Instructs the scheduler that on a misfire situation, the SimpleTrigger is rescheduled to 'now' (even if the associated Calendar excludes 'now') with the repeat count set to what it would be, if it had not missed any firings. This does obey the trigger end-time, so if 'now' is after the end-time the trigger will not fire. |
| 4 | Ignores any missed firing of the trigger (no action is taken for the missed firing), but the repeat count is set to what it would be if the trigger had fired normally. The trigger will fire at the next scheduled time after the current time, taking into account any associated exclusion calendar or end time. The effect is that missed trigger occurrences will be skipped. |
| 5 | Ignores any missed firing of the trigger (no action is taken for the missed firing), but the repeat count is left unchanged. The trigger will fire at the next scheduled time after the current time, taking into account any associated exclusion calendar or end time. The effect is that missed trigger occurrences happen later, past the last expected occurrence. |

### <a id="Calendar_Trigger"></a>Calendar Trigger

A calendar trigger lets you schedule a job to run multiple times based on any combination of time and date. Its properties let you define single values, ranges, or wild-cards for minutes, hours, days, weeks, or months. For example, you can run a report every 15 minutes from 10 AM to noon every Monday.

The following properties define the recurrence pattern of a calendar trigger:

| Property (as input) | Description |
| --- | --- |
| `calendarTrigger` <br>(conditional) | A container for the following properties, itself contained in a required `trigger`. For input, you must specify either the `simpleTrigger` or the `calendarTrigger`. |
| `id` (ignored) | An internal ID of the calendar trigger that has no outside use. |
| `version` (ignored) | An internal version number that has no outside use. |
| `timezone` <br>(optional) | The timezone for all dates and times used by the trigger, for example `"America/Los_Angeles"`. By default, the trigger uses the same time zone as the server. The time zone names are those supported by `java.time.ZoneID`, which are defined in the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |
| `startType` <br>(optional) | Determines when the job becomes active. Supported values:<br>`START_TYPE_NOW` - The job starts immediately, and the trigger may fire right away. This is the default value when this property is omitted.<br>`START_TYPE_SCHEDULE` - The trigger will not fire until the specified `startDate`. |
| `startDate` <br>(conditional) | The date and time at which the job will be active, required when `startType=START_TYPE_SCHEDULE`. The trigger will not fire before this time; it will only fire for calendar occurrences that happen after this time. The format is "yyyy-MM-dd HH:mm" and the timezone property is applied. |
| `endDate` <br>(optional) | The date and time at which the job will stop. The trigger will not fire after this time, unless a misfire occurs and the misfire policy allows it. The format is "yyyy-MM-dd HH:mm" and the timezone property is applied. |
| `calendarName` <br>(optional) | The name of a previously defined exclusion calendar. An exclusion calendar defines a set of dates or times when the job will not run, for example a list of holidays. You can update the exclusion calendar without changing the job. For information about creating and modifying exclusion calendars, see [The jobs calendars Service](jobscalendars.md). |
| `minutes` <br>(required) | Specifies the minute or minutes at which the trigger fires on a given hour. The value can consist of the following tokens:<br>- A single minute value between 0 and 59.<br>- A range of minutes, for example 0-10 means the trigger fires every minute starting from HH:00 to HH:10. Minute values and ranges can be concatenated using commas as separators.<br>- A minute value with an increment, for example 5/10 means that the trigger fires every 10 minutes starting from HH:05.<br>- `*` means the trigger fires every minute of the hour. |
| `hours` <br>(required) | Specifies the hour or hours during which the trigger fires on a given day. The minutes property determines when during the hour that the trigger fires, possibly multiple times. All hours are specified in the 24-hour format. The value can consist of the following tokens:<br>- A single hour value between 0 and 23.<br>- A range of hours, for example 8-16 means the trigger fires every hour from 8 AM to 4 PM. Hour values and ranges can be concatenated using commas as separators.<br>- An hour value with an increment, for example, 10/2 means the trigger fires during the hour every 2 hours starting from 10 AM.<br>- `*` means the trigger fires during every hour. |
| `months` <br>(required) | A list of `month` values during which the trigger fires. Can be used in addition to `weekDays` or `monthDays` below to suppress the trigger during certain months. The month values are 1 for January and 12 for December. In JSON, it has the following syntax:<br><code>"months"&#58; &#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"month"&#58; &#91;"3", "6", "9", "12"&#93;<br>&#125;</code> |
| `daysType` <br>(required) | Determines how the trigger days are defined:<br>- `WEEK` means the trigger fires on a weekly pattern defined in the `weekDays` below.<br>- `MONTH` means the trigger fires on a monthly pattern defined in the `monthDays` below.<br>- `ALL` means the trigger fires every single day at the time or times defined by the `hours` and `minutes` properties. |
| `weekDays` <br>(conditional) | Specifies a list of days of the week on which the trigger fires, to be repeated every week. This is required if `daysType=WEEK`, and ignored otherwise. The day values are 1 for Sunday and 7 for Saturday. On the designated days, the trigger fires at the time or times defined by the `hours` and `minutes` properties. In JSON, it has the following syntax:<br><code>"weekDays"&#58; &#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;"day"&#58; &#91;"1", "4", "6"&#93;<br>&#125;</code> |
| `monthDays` <br>(conditional) | Specifies the days of the month on which the trigger fires, to be repeated every month. This is required if `daysType=MONTH`, and ignored otherwise. On the designated days, the trigger fires at the time or times defined by the `hours` and `minutes` properties. The value can consist of the following tokens:<br>- A single day value between 1 and 31.<br>- A range of days, for example 2-5 means the trigger fires during each day starting from the 2nd to the 5th of the month. Day values and ranges can be concatenated using commas as separators, for example `"1,3,5-22"`.<br>- A day value with an increment, for example 1/5 means the trigger fires every 5 days starting on the 1st of the month.<br>- `*` means the trigger fires during every day. |
| `misfireInstruction` <br>(optional) | An integer value that defines the behavior if the trigger did not fire when scheduled. The values of `misfireInstruction` are described in the next table. A misfire occurs if JasperReports Server or its Quartz scheduler component is offline when a trigger was supposed to happen and run a job. It can also occur if all threads of the scheduler are busy and the job cannot run when the trigger should fire. When the scheduler restarts or a thread becomes available again, it checks for any triggers that did not fire on time and takes action based on the `misfireInstruction`. The misfire instruction does not apply if the trigger fires normally but the report encounters an error. The default value is 0 when this property is omitted. |

For example, the following calendar trigger should run at 3:30 AM every Monday in every month.

```
"trigger": {
    "calendarTrigger": {
        "timezone": "America/Denver",
        "startType": 2,
        "startDate": "2022-02-22 00:00",
        "misfireInstruction": 0,
        "minutes": "30",
        "hours": "3",
        "daysType": "WEEK",
        "weekDays": {
            "day": ["2"]
        },
        "months": {
            "month": ["1","2","3","4","5","6","7","8","9","10","11","12"]
        }
    }
}
```

Choose a misfire policy based on how frequently your job runs and how critical it is. For example, an outage may last one to two hours, and if a daily report is critical, you may want it to run as soon as the scheduler is able. However, if a report runs every hour, you may want to ignore missed reports and wait for the next scheduled time. Note that different policies may have the same effect depending on how the trigger is defined, but also the same policy may have different effects on different trigger types.

| misfireInstruction | Description for Calendar Triggers |
| --- | --- |
| 0 (default) | No instruction (same behavior as option -1 below). Does not trigger the job that misfired, and takes no action. This is the default behavior if no `misfireInstruction` is defined. The trigger will fire the next time according to the times and days that were defined. |
| -1 | Ignore misfire policy. Instructs the scheduler that the trigger will never be evaluated for a misfire situation, and that the scheduler will simply try to fire it as soon as it can, and then update the trigger as if it had fired at the proper time. This value has the same effect as 0: take no action and wait for the next calendar trigger. |
| -999 | Called the smart policy. Instructs the scheduler that on a misfire situation, the custom `updateAfterMisfire` method is called on the trigger to determine the misfire action. In this case, you must define and enable a custom trigger class on the server (this is beyond the scope of this documentation). |
| 1 | Run now: instructs the scheduler to trigger now, which is the time the misfire is detected. If the outage covers several trigger times, they will each have a misfire, and with this value, they will each run now. |
| 2 | Ignores any missed firings of the trigger (no action is taken for the missed firing), but updates the trigger to fire at the next scheduled time after now, taking into account any associated exclusion calendar or end time. The effect is that missed trigger occurrences will be skipped. |

### <a id="Job_Output_Properties"></a>Job Output Properties

The output properties define the folders and filenames for the output files that are generated each time a scheduled job runs successfully.

| Property (as input) | Description |
| --- | --- |
| `repositoryDestination` <br>(optional) | A container for the following properties. |
| `id` (ignored) | An internal ID of the repository destination that has no outside purpose. |
| `version` (ignored) | An internal version number that has no outside purpose. |
| `saveToRepository` <br>(optional) | A boolean that determines whether the output is written as file resources in the repository. The default value is true. Use the next two parameters to specify the location of the files. When false, no output is written to the repository, local file system, or remote FTP, and the output files are sent only by email if configured. |
| `UsingDefaultReportOutputFolderURI` <br>(optional) | A boolean that determines if the output is written to the default folder: /public/Samples/Reports or /public/Samples/Dashboards (these folders can be configured as described in the *JasperReports Server Administrator Guide*). By default, this is false and you must specify the `folderURI`. |
| `folderURI` <br>(conditional) | Defines a folder in the repository where the output file resources will be saved. This repository URI is relative to the scope of the user who authenticates the REST call. This property is required if you do not use the default output folder above. |
| `outputDescription` <br>(optional) | A string that becomes the description of the output file resources in the repository. |
| `sequentialFilenames` <br>(optional) | A boolean that indicates whether output files have the time stamp pattern in the next parameter appended to the base filename. The default value is false. |
| `timestampPattern` <br>(conditional) | A string containing "yyyyMMddHHmm" tokens to append a timestamp to the base filename. This takes effect if `sequentialFilenames` is true. For example, an hourly trigger might use "yyyyMMdd-HHmm" but a daily trigger only "yyyy-MM-dd". Characters in the pattern must be valid in file names where the output is being written (repository, local file system, or remote FTP). There is an implicit "-" (dash) character added between the base file name and the pattern, for example, the pattern "MM-dd" becomes basename-02-14.pdf. |
| `overwriteFiles` <br>(optional) | A boolean to determine the behavior when a newly generated output file has the same name as a previous one. When true, the new file overwrites the old one. When false, the old file is not overwritten and the new file is not stored, though it is sent by email if configured. The default value is true. Use the `sequentialFilenames` and `timestampPattern` to create unique file names if you wish to store every generated output. |
| `outputLocalFolder` <br>(optional) | Specifies a path in the local file system (of the JasperReports Server host) for writing output files. The user running the server process must have write permission in that location. When specified, file system output is always in addition to repository output, and the output is written to both the repository and the local folder.<br>Before setting this property, the server must be configured to allow it. In the file `.../WEB-INF/applicationContext.xml`, you must set the `enableSaveToHostFS` property to `true`. However, this setting also enables file system output from the scheduler user interface for all users, which could be a security risk.<br>The file names to be written are the same as for the repository, therefore the `baseOutputFilename` and sequential pattern must be valid on the host file system. The file overwrite and sequential filename behavior also apply to file system output. |
| `outputFTPInfo` <br>(optional) | Contains parameters for writing output files to a remote FTP location. For more information, see [FTP Output](#FTP_Output). |

### <a id="FTP_Output"></a>FTP Output

You have the option to specify output to a remote server through FTP (File Transfer Protocol). When specified, FTP output is always in addition to repository output, and the output is written to both the repository and the FTP location. The file names to be written are the same as for the repository, therefore the `baseOutputFilename` and sequential pattern must be valid on the FTP file system. The file overwrite and sequential filename behavior also apply to FTP output.

Specify the FTP server, authentication, remote path, and other FTP settings in the following properties:

| Property (as input) | Description |
| --- | --- |
| `outputFTPInfo` <br>(optional) | A container for the following properties, itself contained in `repositoryDestination`. |
| `type` <br>(optional) | Type of FTP connection requested: `ftp` (default), `ftps`, or `sftp`. |
| `serverName` <br>(optional) | The domain and host name of the FTP server, for example "ftp.example.com". |
| `port` <br>(optional) | Integer value that specifies the port number of the FTP server. The default value depends on the connection type: `ftp` = 21, `ftps` = 990, and `sftp` = 22. |
| `userName` <br>(conditional) | The login user name for the FTP server. |
| `password` <br>(conditional) | The login password for the given userName on the FTP server. |
| `folderPath` <br>(conditional) | The path of the folder where the job output resources should be created. |
| `implicit` <br>(optional) | Specifies the security mode for FTPS, Implicit if true (default) or Explicit if false. If implicit is true, the default port is set to 990. |
| `protocol` <br>(optional) | Specifies the secure socket protocol to be used, for example SSL or TLS. |
| `prot` <br>(optional) | Specifies the PROT command for FTP. Supported values:<br>- C - Clear<br>- S - Safe (SSL protocol only)<br>- E - Confidential (SSL protocol only)<br>- P - Private |
| `pbsz` <br>(optional) | Specifies the protection buffer size: a decimal integer from 0 to (2^32)-1. The default is 0. |
| `sshKey` <br>(conditional) | When using SFTP authentication, store the SSH key file in the repository and specify its repository URI in this property. For more information about secure files in the repository, see the *JasperReports Server Administrator Guide*. |
| `sshPassphrase` <br>(conditional) | When using SFTP authentication, specify the passphrase for the SSH private key file stored in the repository. |

The following example shows a simple use of `outputFTPInfo` in XML:

```
<job> 
    <reportUnitURI>/reports/samples/AllAccounts</reportUnitURI> 
    <label>MyJob</label>
    <description>MyJob description</description>
    <baseOutputFilename>WeeklyAccountsReport</baseOutputFilename> 
    <repositoryDestination> 
        <folderURI>/reports/samples</folderURI> 
        <overwriteFiles>true</overwriteFiles> 
        <sequentialFilenames>false</sequentialFilenames>
        <outputFTPInfo>
            <serverName>ftpserver.example.com</serverName>
            <userName>ftpUser</userName>
            <password>ftpPassword</password>
            <folderPath>/shared/users/ftpUser</scheduledOutput>
        </outputFTPInfo>
    </repositoryDestination> 
    <outputFormats>
        <outputFormat>XLS</outputFormat>
        <outputFormat>PDF</outputFormat>
    </outputFormats>
  ... 
</job>
```

### <a id="Job_Output_Email"></a>Job Output Email

When a job runs successfully, the properties in `mailNotification` specify email recipients for the report output files. You can specify subject and body content, and you can choose to send output as attachments or links. When a job fails, no report output is sent but you have the option to configure an error message in [Job Status Email](#Job_Status_Email).

<table markdown="1">
<tr>
<th markdown="span">Property (as input)</th>
<th markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`mailNotification` <br>(optional)</td>
<td markdown="span">This container and the following properties are optional. When omitted, the report output is not sent by email.</td>
</tr>
<tr>
<td markdown="span">`id` (ignored)</td>
<td markdown="span">An internal ID of the `mailNotification` container that has no outside purpose.</td>
</tr>
<tr>
<td markdown="span">`version` (ignored)</td>
<td markdown="span">An internal version number that has no outside purpose.</td>
</tr>
<tr>
<td markdown="span">`toAddresses` <br>(required)</td>
<td markdown="span">A list of addresses to which job output emails are sent. This property is required if you are sending an output email.</td>
</tr>
<tr>
<td markdown="span">`ccAddresses` <br>(optional)</td>
<td markdown="span">A list of addresses to which job output emails are CC'd.</td>
</tr>
<tr>
<td markdown="span">`bccAddresses` <br>(optional)</td>
<td markdown="span">A list of addresses to which job output emails are BCC'd.</td>
</tr>
<tr>
<td markdown="span">`subject` <br>(optional)</td>
<td markdown="span">A string that is used as a subject line for all output emails from this job.</td>
</tr>
<tr>
<td markdown="span">`messageText` <br>(optional)</td>
<td markdown="span">A string that is used in the body of output emails for this job, unless HTML output is selected for the email body below.</td>
</tr>
<tr>
<td markdown="span">`resultSendType` <br>(required)</td>
<td markdown="span">Determines whether output files are attached to the notification email. Each value has a different behavior and you must set this property based on your other properties:<br>`SEND` - The links to the report output in the repository are appended to the message body, and no files are attached. This option is valid only if `saveToRepository` is set to true in the job descriptor.<br>`SEND_ATTACHMENT` - The output files are sent as individual attachments to the email.<br>`SEND_EMBED` - The HTML output is embedded in the email body, and any other output files are sent as individual attachments. This option is valid only if HTML output is specified in `outputFormats` for a report.<br>`SEND_ATTACHMENT_ZIP_ALL` - The output files are sent as a single zipped attachment to the email.<br>`SEND_EMBED_ZIP_ALL_OTHERS` - The HTML output is embedded in the email body, and any other output files are sent as a single zipped attachment. This option is valid only if HTML output is specified in `outputFormats` for a report.</td>
</tr>
<tr>
<td markdown="span">`skipEmptyReports` <br>(optional)</td>
<td markdown="span">A boolean that suppresses the output email when the report is empty (successful completion but no content).</td>
</tr>
<tr>
<td markdown="span">`skipNotificationWhenJobFails` <br>(ignored)</td>
<td rowspan="2" markdown="span">Two legacy properties that do not affect email notification. Use the properties in the `alert` container below to specify failure notifications.</td>
</tr>
<tr>
<td markdown="span">`includingStackTraceWhenJobFails` <br>(ignored)</td>
</tr>
</table>

### <a id="Job_Status_Email"></a>Job Status Email

The second type of notifications is job success and failure emails specified in the `alert` container. These messages indicate whether the job ran successfully or not, and contain an error message in case of failure. They do not include the report output in case of success.

Regardless of any settings here, the scheduler sends completion status to the job owner and the administrators of the same organization on each job trigger, assuming those users have email addresses defined in their profiles. You can change this behavior, as described in the configuration chapter of the *JasperReports Server Administrator Guide*. The scheduler also sends a server message in case of job failure (visible to administrators in **View > Messages**).

| Property (as input) | Description |
| --- | --- |
| `alert` <br>(optional) | This container and the following properties are optional. When omitted, the server sends only the default notifications listed above. |
| `id` (ignored) | An internal ID of the `alert` container that has no outside purpose. |
| `version` (ignored) | An internal version number that has no outside purpose. |
| `jobState` <br>(required) | Selects which job status events trigger an email notification: `ALL`, `FAIL_ONLY`, `SUCCESS_ONLY`, or `NONE`. This property is required if you are sending a status email, however `NONE` is the same as not specifying an `alert`. |
| `toAddresses` <br>(required) | A list of addresses to which job status emails are sent. This property is required if you are sending a status email. |
| `subject` <br>(optional) | A string that is used as a subject line for all status email from this job. |
| `messageText` <br>(optional) | A string that is used in the body of an email for a successful job completion. |
| `messageTextWhenJobFails` (optional) | A string that is used in the body of an email when the job fails. Additional information can be added to failure notifications with the following two properties. |
| `includingReportJobInfo` (optional) | Appends the job info (label and id) to the email body. |
| `includingStackTrace` (optional) | In the case of a job failure, appends the stack trace to the email body. This includes the exception that caused the report to fail. |

## <a id="Creating_a_Job"></a>Creating a Job

Contrary to REST conventions, the jobs service uses the PUT method to create a job and the POST method to modify a job. To schedule a report, report option, or dashboard, specify its properties in a `job` descriptor and use the PUT method of the jobs service. Specify the repository path to the resource being scheduled inside the job descriptor.

The user who is authenticated when making this request become the owner of the job that is created. This affects who can view the job and who receives notifications.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/job+xml`<br>`application/job+json`</td>
<td colspan="2" markdown="span">A well-formed XML or JSON `job` descriptor as described in [The job Descriptor](#The_job_Descriptor). You need to only specify the relevant properties in the job descriptor. Do not include any null properties.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/job+xml`<br>`accept: application/job+json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">201 Created - The body contains the job descriptor of the newly created job. It is similar to the one that was sent but now contains the `jobID` for the new job and other default property values.</td>
<td markdown="span">404 Not Found - When the report specified in the job descriptor is not found in the server.</td>
</tr>
</table>

The following example shows a basic job descriptor in JSON:

```
{
    "label": "Sample Job Name",
    "description": "Sample description",
    "trigger": {
        "simpleTrigger": {
            "timezone": "America/Los_Angeles",
            "startType": 2,
            "startDate": "2019-04-21 10:00",
            "occurrenceCount": 1,
            "recurrenceInterval": 1,
            "recurrenceIntervalUnit": "DAY"
        }
    },
    "source": {
        "reportUnitURI": "/adhoc/topics/Cascading_multi_select_topic",
        "parameters": {
            "parameterValues": {
                "Country_multi_select": ["Mexico"],
                "Cascading_name_single_select": ["Chin-Lovell Associates"],
                "Cascading_state_multi_select": ["DF","Jalisco","Mexico"]
            }
        }
    },
    "baseOutputFilename": "Cascading_multi_select_report",
    "outputTimeZone": "America/Los_Angeles",
    "repositoryDestination": {
        "saveToRepository": true,
        "folderURI": "/temp",
        "overwriteFiles": true,
        "sequentialFilenames": false
    },
    "outputFormats": {
        "outputFormat": ["PDF", "XLS"]
    }
}
```

The following example shows a basic job descriptor in XML. As of release 7.5, input values must use the special type syntax below to pass strings, integers, and dates. The collection element is required even for a single value, and the item element is always of type string, as shown below:

```
<job>
    <label>Sample Job Name</label>
    <description>Sample description</description>
    <simpleTrigger>
        <timezone>America/Los_Angeles</timezone>
        <startType>2</startType>
        <startDate>2019-04-21 10:00</startDate>
        <occurrenceCount>1</occurrenceCount>
        <recurrenceInterval>1</recurrenceInterval>
        <recurrenceIntervalUnit>DAY</recurrenceIntervalUnit>
    </simpleTrigger>
    <source>
        <reportUnitURI>/adhoc/topics/Cascading_multi_select_topic</reportUnitURI>
        <parameters>
            <parameterValues>
                <entry>
                    <key>StringParameter</key>
                    <value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                           xsi:-type="collection">
                        <item xmlns:xs="http://www.w3.org/2001/XMLSchema"
                              xsi:type="xs:string">Mexico</item></value>
                </entry>
                <entry>
                    <key>IntegerParameter</key>
                    <value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                           xsi:-type="collection">
                        <item xmlns:xs="http://www.w3.org/2001/XMLSchema"
                              xsi:type="xs:string">123456</item></value>
                </entry>
                <entry>
                    <key>DateParameter</key>
                    <value xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                           xsi:-type="collection">
                        <item xmlns:xs="http://www.w3.org/2001/XMLSchema"
                              xsi:type="xs:string">2021-12-31</item></value>
                </entry>
            </parameterValues>
        </parameters>
    </source>
    <baseOutputFilename>Cascading_multi_select_report</baseOutputFilename>
    <outputTimeZone>America/Los_Angeles</outputTimeZone>
    <repositoryDestination>
        <saveToRepository>true</saveToRepository>
        <folderURI>/temp</folderURI>
        <overwriteFiles>true</overwriteFiles>
        <sequentialFilenames>false</sequentialFilenames>
    </repositoryDestination>
    <outputFormats>
        <outputFormat>PDF</outputFormat>
        <outputFormat>XLS</outputFormat>
    </outputFormats>
</job>
```

If needed, you can configure the server to accept the other parameters and keep them with the newly created job, but the default is to store only the required properties. For more information, see [Storing Additional Job Properties](#Storing_Additional_Job_Properties).

The response of the PUT request is the descriptor of the newly created job, similar to the result of the GET request shown in [Viewing a Job Definition](#Viewing_a_Job_Definition). It includes all the properties of the job descriptor, including the server-assigned ID and all the null properties.

## <a id="Viewing_Job_Status"></a>Viewing Job Status

The following method returns the current state of a job:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/<jobID>/state/`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - Body contains the `state` descriptor.</td>
<td markdown="span">404 Not Found - When the specified `<jobID>` does not exist or the job is no longer active.</td>
</tr>
</table>

The following example shows a typical response in XML:

```
<state>
    <nextFireTime>2022-03-29T18:01:00-07:00</nextFireTime>
    <previousFireTime>2022-03-28T18:01:00-07:00</previousFireTime>
    <value>NORMAL</value>
</state>
```

Either of the fire times may be missing, for example there is no `previousFireTime` if the job has not fired yet, or there is no `nextFireTime` if the job is currently running its last trigger time. The `value` property can be: `NORMAL`, `EXECUTING`, `PAUSED`, or some error state.

## <a id="Modifying_a_Job"></a>Modifying a Job

Contrary to REST conventions, the jobs service uses the PUT method to create a job and the POST method to modify a job. There are two POST methods for editing the properties of a job. The first method is simpler but the second method is more versatile.

The first method replaces the entire definition of a single job with a new descriptor. To modify an existing job definition, use the GET method to read its `job` descriptor, modify the desired properties, then use the following POST method:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/<jobID>/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/job+xml`<br>`application/job+json`</td>
<td colspan="2" markdown="span">A complete, well-formed XML or JSON `job` descriptor, as described in [The job Descriptor](#The_job_Descriptor). It may include null properties and other default values that are ignored when using the descriptor as input, as in the result of [Viewing a Job Definition](#Viewing_a_Job_Definition).</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/job+xml`<br>`accept: application/job+json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The response includes the complete `job` descriptor updated with the submitted changes.</td>
<td markdown="span">404 Not Found - When the specified `<jobID>` does not exist or the job is no longer active.</td>
</tr>
</table>

The second POST method lets you modify individual properties in one or more existing jobs. See the examples below:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">`jobID` string</td>
<td colspan="2" markdown="span">Can be used multiple times to create a list of job IDs to update.</td>
</tr>
<tr>
<td markdown="span">`replaceTriggerIgnoreType`</td>
<td markdown="span">true / false</td>
<td colspan="2" markdown="span">Specify true when you send a new trigger type. By default, this is false, and the trigger can be updated but not changed to a different type.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`<br>`application/xml`</td>
<td colspan="2" markdown="span">A well-formed `jobModel` descriptor, which is a fragment of a job descriptor containing only the properties to be updated. See the examples below.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`<br>`accept: application/xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The array or list of jobs that were modified.</td>
<td markdown="span">404 Not Found - When the specified `<jobID>` does not exist or the job is no longer active.</td>
</tr>
</table>

In this usage, the POST method allows you to send a partial job description, called a `jobModel` that contains any subset of the job descriptor's properties. This update applies to one or more jobs whose ID is specified by the `id` argument. For example, the following simple request updates the job description in several jobs:

```
POST http://localhost:8080/jasperserver-pro/rest_v2/jobs?id=3798&id=3802&id=3806

<jobModel>
    <description>This description updated in bulk</description>
</jobModel>
```

The `jobModel` provides two mechanisms to perform more complex updates:

- You can describe nested structures by using the *nestedName*`Model` equivalent element. Like the `jobModel`, nested model elements contain only the subset that you want to modify. Thus you could change one value within a parameter, the end date within a schedule, or an email address within a notification.
- You can remove the definition of an element by using the `is`*PropertyName*`Modified` element and giving it the value true. This indicates that the element's new value is null, and thus that the element should be removed altogether from the job descriptor.

In the following example, the description is removed from the target jobs, the trigger's time zone is modified, and the file name is changed. Note that XML descriptors do not use the `trigger` container and thus do not have a `triggerModel` container:

JSON:

```
 {
          "label":"Modified label",
          "isDescriptionModified":true,
          "triggerModel":{
              "simpleTriggerModel":{
                  "timezone":"Europe/Helsinki",
              }
          }
          "baseOutputFilename":"NewOutputName"
      }
```

XML:

```
<jobModel>
          <label>Modified label</label>
          <isDescriptionModified>true</isDescriptionModified>
          <simpleTriggerModel>
              <timezone>Europe/Helsinki</timezone>
          </simpleTriggerModel>
          <baseOutputFilename>NewOutputName</baseOutputFilename>
      </jobModel>
```

The response has an array or list of `jobId` elements that were updated:

JSON:

```
 {"jobId":[8322,8326]}
```

XML:

```
<jobIdList>
          <jobId>8322</jobId>
          <jobId>8326</jobId>
      </jobIdList>
```

## <a id="Pausing_Jobs"></a>Pausing Jobs

The following method pauses currently scheduled job execution, also called disabled in the user interface. Pausing keeps the job schedule and all other details but prevents the job from running. It does not delete the job.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/pause/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`<br>`application/json`</td>
<td colspan="2" markdown="span">An array or list of job IDs to pause. See the example below. If the body of the request is empty, or the list is empty, all jobs in the scheduler are paused.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`<br>`accept: application/xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The array or list of jobs that were paused. Jobs specified with a `<jobID>` that does not exist are ignored without error.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same format, an array, or list of `jobId` elements:

|   |
| --- |
| <code>JSON&#58; &#123;"jobId"&#58;&#91;1236,1240,1244,1248&#93;&#125;<br><br>XML&#58; &lt;jobIdList&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jobId&gt;1236&lt;/jobId&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jobId&gt;1240&lt;/jobId&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jobId&gt;1244&lt;/jobId&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jobId&gt;1248&lt;/jobId&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/jobIdList&gt;</code> |

## <a id="Resuming_Jobs"></a>Resuming Jobs

Use the following method to resume any or all paused jobs in the scheduler. Resuming a job means that any defined trigger in the schedule that occurs after the time it is resumed will cause the report to run again. Missed triggers that occur before the job is resumed are never run.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/resume/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`<br>`application/json`</td>
<td colspan="2" markdown="span">An array or list of job IDs to resume. See the example below. If the body of the request is empty, or the list is empty, all paused jobs in the scheduler is resumed.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`<br>`accept: application/xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The array or list of jobs that were resumed. Jobs specified with a `<jobID>` that does not exist are ignored without error.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same format, an array, or list of `jobId` elements:

JSON:

```
{"jobId":[1236,1240]}
```

XML:

```
 <jobIdList>
          <jobId>1236</jobId>
          <jobId>1240</jobId>
      </jobIdList>
```

## <a id="Restarting_Failed_Jobs"></a>Restarting Failed Jobs

Use the following method to rerun failed jobs in the scheduler. For each job to be restarted, the scheduler creates an immediate single-run copy of the job, to replace the one that failed. Therefore, all jobs listed in the request body will run once immediately after issuing this command. The single-run copies have a misfire policy set so that they do not trigger any further failures (`MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY`). If the single-run copies fail themselves, no further attempts are made automatically.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/restart/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`<br>`application/json`</td>
<td colspan="2" markdown="span">An array or list of job IDs to restart. See the example below.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`<br>`accept: application/xml`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The array or list of jobs that were restarted.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same array or list of `jobId` elements:

JSON:

```
 {"jobId":[8320,8324]}
```

XML:

```
<jobIdList>
          <jobId>8320</jobId>
          <jobId>8324</jobId>
      </jobIdList>
```

## <a id="Deleting_Jobs"></a>Deleting Jobs

Use the DELETE method to remove jobs from the scheduler. The first form deletes a single job:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs/<jobID>/`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains the ID of the deleted job.</td>
<td markdown="span">404 Not Found - When the specified job is not found in the server or the job is no longer active.</td>
</tr>
</table>

The second form deletes multiple jobs:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">Multiple String</td>
<td colspan="2" markdown="span">Enter as many job IDs as you want to delete, for example:<br>`?id=5594&id=5640&id=5762`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/xml`<br>`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The content is a list of deleted jobs, as shown in the example below.</td>
<td markdown="span"> </td>
</tr>
</table>

The list of deleted jobs in the response has an array or list of `jobId` elements:

JSON:

```
{"jobId":[5594,5640,5762]}
```

XML:

```
 <jobIdList>
          <jobId>5594</jobId>
          <jobId>5640</jobId>
          <jobId>5762</jobId>
      </jobIdList>
```

## <a id="Storing_Additional_Job_Properties"></a>Storing Additional Job Properties

When sending a job descriptor as described in [The jobs Service](#Scheduling_a_Report), the server does not store all properties in the descriptor, only the ones needed to define the job. If you wish to keep any additional parameters in the newly created job, you can configure the server so that all valid job properties submitted to the `jobs` service are stored.

Locate the following file and modify the configuration bean. After saving the new configuration, you must restart the server for the change to take effect.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Storing Additional Job Parameters</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">.../WEB-INF/applicationContext-cascade.xml</td>
</tr>
<tr>
<th markdown="span">Bean</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`allowExtraReportParameters`</td>
<td colspan="2" markdown="span">The default value is `false`, and only essential job properties are stored when creating a job.<br>When set to `true`, all valid job descriptor properties sent when creating the job are stored in the newly created job.</td>
</tr>
</table>
