# The reports Service

The `rest_v2/reports` service has a simple API for obtaining report output, such as PDF and XLSX. The service also provides functionality to interact with running reports, report options, and input controls.

This chapter includes the following sections:

- Running a Report
- Finding Running Reports
- Stopping a Running Report

## Running a Report

The reports service allows clients to receive report output in a single request-response. The reports service is a synchronous request, meaning the caller is blocked until the report is generated and returned in the response. For large datasets or long reports, the delay can be significant. If you want to use a non-blocking (asynchronous) request, see [The reportExecutions Service](the-reportexecutions-service.md)

The output format is specified in the URL as a file extension to the report URI.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/reports/path/to/report.&lt;format&gt;?&lt;arguments&gt;</code><br>http://&lt;host&gt;:&lt;port&gt;/jrio/**rest_v2/reports**/path/to/report**.**&lt;format&gt;?&lt;arguments&gt; |   |   |
| Argument | Type/Value | Description |   |
| <code>&lt;format&gt;</code> | <code>outputtype</code> | One of the following: <code>pdf</code>, <code>html</code>, <code>xlsx</code>, <code>rtf</code>, <code>csv</code>, <code>xml</code>, <code>docx</code>, <code>odt</code>, <code>ods</code>, <code>jrprint</code>.<br>As of JasperReports Server 6.0, it is also possible to specify <code>json</code> if your reports are designed for data export. For more information, see the JasperReports Library samples documentation.<br>One of the following formats:<br>- Regular output: html, pdf, csv, docx, pptx, xlsx, rtf, odt, ods, xml<br>- Metadata output: data_csv, data_xlsx, data_json |   |
|   | **•** | Regular output: html, pdf, csv, docx, pptx, xlsx, rtf, odt, ods, xml |   |
|   | **•** | Metadata output: data_csv, data_xlsx, data_json |   |
| <code>page?</code> | <code>Integer &gt; = 0</code> | An integer value is used to export a specific page.<br>Passing 0 (zero) as the page parameter is accepted, and a blank report is displayed. |   |
| <code>anchor?</code> | <code>String</code> | An anchor name in the generated report. |   |
| <code>ignorepagination?</code> | <code>Boolean</code> | When set to true, the report is generated as a single page. This can be useful for some formats such as csv. When omitted, this argument's default value is false and the report is paginated normally. |   |
| <code>&lt;parameter&gt;</code> | <code>String</code> | Any parameter that is defined for the report. Parameters that are multivalue may appear more than once. See examples below. |   |
| <code>&lt;inputControl&gt;</code> | <code>String</code> | Any input control that is defined for the report. Input controls that are multi-select may appear more than once. See examples below.<br>By default, the input values are case sensitive. To change them to case insensitive, set <code>inputControl.handler.values.caseSensitive=false</code> in the <code>jasperserver-pro/WEB-INF/js.config.properties</code> file. |   |
| <code>interactive?</code> | <code>Boolean</code> | In the commercial edition of the server, where HighCharts are used in the report, this property determines the generation of the JavaScript required for interaction when exported to HTML. By default it is true. If set to false, the chart is generated as a non-interactive image file. |   |
| <code>onePagePerSheet?</code> | <code>Boolean</code> | Valid only for the XLS format. When the value is true, each page of the report is on a separate spreadsheet. If false or omitted, the entire report is on a single spreadsheet. For long reports, set this argument to true, otherwise the report does not fit on a single spreadsheet and causes an error. |   |
| <code>reportContainerWidth?</code> | <code>Integer</code> | This property specifies the width of the report container. A report specifying this parameter with integer values receives the current screen size width when the report is run. |   |
| <code>baseUrl</code> | <code>String</code> | Specifies the base URL that the reportusesuses to load static resources such as JavaScript files. You can also set the deploy.base.url property in the .../WEB-INF/js.config.properties file to set this value permanently. If both are set, the baseUrl parameter in this request takes precedence.<br>Specifies the base URL that the report uses to load static resources such as JavaScript files. |   |
| <code>attachmentsPrefix</code> | <code>attachments</code> | For HTML output, this property specifies the URL path to use for downloading the attachment files (JavaScript and images). |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content is the requested file. |   |   | 400 Bad Request – When incorrect format is provided in the Get request.<br>404 Not Found – When the specified report URI is not found in the repository. |

The following examples show various combinations of formats, arguments, and input controls:

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.html (all pages)`

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.html?page=43`

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.pdf (all pages)`

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.pdf?page=1`

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/EmployeeAccounts.html?EmployeeID=sarah_id`

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/Cascading_multi_select_report.html? Country_multi_select=USA&Cascading_state_multi_select=WA&Cascading_state_multi_select=CA`

http://&lt;host&gt;:&lt;port&gt;/jrio/rest_v2/reports/samples/reports/FirstJasper.html (all pages)

http://&lt;host&gt;:&lt;port&gt;/jrio/rest_v2/reports/samples/reports/FirstJasper.html?page=5

http://&lt;host&gt;:&lt;port&gt;/jrio/rest_v2/reports/samples/reports/FirstJasper.pdf (all pages)

http://&lt;host&gt;:&lt;port&gt;/jrio/rest_v2/reports/samples/reports/FirstJasper.pdf?page=5

http://&lt;host&gt;:&lt;port&gt;/jrio/rest_v2/reports/samples/reports/chartthemes/ChartThemesReport.pdf?chartTheme=aegean

| ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    JasperReports Server  JasperReports IO does not support exporting Highcharts charts with background images to PDF, ODT, DOCX, or RTF formats. When exporting or downloading reports with Highcharts that have background images to these formats, the background image is removed from the chart. The data in the chart is not affected. |
|---|---|

## Finding Running Reports

The reports service provides functionality to stop reports that are running. Reports can be running from user interaction, web service calls, or scheduling. The following method provides several ways to find reports that are currently running, in case the client wants to stop them.

| ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    This syntax of the reports service is deprecated. See [The reportExecutions Service](the-reportexecutions-service.md). |
|---|---|

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/reports/path/to/report/</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/reports?&lt;arguments&gt;</code> |   |   |
| Argument | Type/Value | Description |   |
| <code>jobID?</code> | <code>String</code> | Find the running report based on its <code>jobID</code> in the scheduler. |   |
| <code>jobLabel?</code> | <code>String</code> | Find the running report based on its <code>jobLabel</code> in the scheduler. |   |
| <code>userName?</code> | <code>String</code> | Name of user who has scheduled a report, in the format <code>&lt;username&gt;%7C&lt;organizationID&gt;</code>. In the commercial editions, <code>%7C&lt;organizationID&gt;</code> is required for all users except system admins (<code>superuser</code>). |   |
| <code>fireTimeFrom?</code> | <code>date/time</code> | Date and time in the following pattern: <code>yyyy-MM-dd&#x27;T&#x27;HH:mmZ</code>. Together, these arguments create a time range to find when the running report was started. Both of the range limits are inclusive. Either argument may be null to signify an open-ended range. |   |
| <code>fireTimeTo?</code> | <code>date/time</code> |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content is a list of execution IDs that can be used for cancellation. |   |   | 404 Not Found – When the specified report URI is not found in the repository. |

For security purposes, the search for running reports has the following restrictions:

- The system administrator (`superuser`) can see and cancel any report running on the server.
- An organization admin (`jasperadmin`) can see every running report. But can cancel only the reports that are started by a user of the same organization or its child organizations.
- A regular user can see every running report, but can cancel only the reports that they initiated.

## Stopping a Running Report

Use the following method to stop a running report, as found with the previous method.

| ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    This syntax of the reports service is deprecated. See [The reportExecutions Service](the-reportexecutions-service.md). |
|---|---|

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/reports/&lt;executionID&gt;/status/</code> |   |   |
| Content-Type |   | Content |   |
| <code>application/xml</code> |   | Either an empty instance of the ReportExecutionCancellation class or<br><code>&lt;status&gt;canceled&lt;/status&gt;</code>. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content also contains:<br><code>&lt;status&gt;canceled&lt;/status&gt;</code>. |   |   | 204 No Content – When the specified execution ID is not found on the server, and the response body is empty. |
