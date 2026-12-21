---
title: "The reports Service"
---

# <a id="top"></a>The reports Service

The `rest_v2/reports` service has a simple API for obtaining report output, such as PDF and XLSX. The service also provides functionality to interact with running reports, report options, and input controls.

This chapter includes the following sections:

- [Running a Report](#Running_a_Report)
- [Finding Running Reports](#Finding_Running_Reports)
- [Stopping a Running Report](#Stopping_a_Running_Report)

## <a id="Running_a_Report"></a>Running a Report

The reports service allows clients to receive report output in a single request-response. The reports service is a synchronous request, meaning the caller is blocked until the report is generated and returned in the response. For large datasets or long reports, the delay can be significant. If you want to use a non-blocking (asynchronous) request, see [The reportExecutions Service](reportexecutions.md)

The output format is specified in the URL as a file extension to the report URI.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report.<format>?<arguments>`<br>http://&lt;host>:&lt;port>/jrio/**rest_v2/reports**/path/to/report**.**&lt;format>?&lt;arguments></td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`<format>`</td>
<td markdown="span">`outputtype`</td>
<td colspan="2" markdown="span">One of the following: `pdf`, `html`, `xlsx`, `rtf`, `csv`, `xml`, `docx`, `odt`, `ods`, `jrprint`.<br>As of JasperReports Server 6.0, it is also possible to specify `json` if your reports are designed for data export. For more information, see the JasperReports Library samples documentation.<br>One of the following formats:<br>- Regular output: html, pdf, csv, docx, pptx, xlsx, rtf, odt, ods, xml<br>- Metadata output: data_csv, data_xlsx, data_json</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Regular output: html, pdf, csv, docx, pptx, xlsx, rtf, odt, ods, xml</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">Metadata output: data_csv, data_xlsx, data_json</td>
</tr>
<tr>
<td markdown="span">`page?`</td>
<td markdown="span">`Integer > = 0`</td>
<td colspan="2" markdown="span">An integer value is used to export a specific page.<br>Passing 0 (zero) as the page parameter is accepted, and a blank report is displayed.</td>
</tr>
<tr>
<td markdown="span">`anchor?`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">An anchor name in the generated report.</td>
</tr>
<tr>
<td markdown="span">`ignorepagination?`</td>
<td markdown="span">`Boolean`</td>
<td colspan="2" markdown="span">When set to true, the report is generated as a single page. This can be useful for some formats such as csv. When omitted, this argument's default value is false and the report is paginated normally.</td>
</tr>
<tr>
<td markdown="span">`<parameter>`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Any parameter that is defined for the report. Parameters that are multivalue may appear more than once. See examples below.</td>
</tr>
<tr>
<td markdown="span">`<inputControl>`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Any input control that is defined for the report. Input controls that are multi-select may appear more than once. See examples below.<br>By default, the input values are case sensitive. To change them to case insensitive, set `inputControl.handler.values.caseSensitive=false` in the `jasperserver-pro/WEB-INF/js.config.properties` file.</td>
</tr>
<tr>
<td markdown="span">`interactive?`</td>
<td markdown="span">`Boolean`</td>
<td colspan="2" markdown="span">In the commercial edition of the server, where HighCharts are used in the report, this property determines the generation of the JavaScript required for interaction when exported to HTML. By default it is true. If set to false, the chart is generated as a non-interactive image file.</td>
</tr>
<tr>
<td markdown="span">`onePagePerSheet?`</td>
<td markdown="span">`Boolean`</td>
<td colspan="2" markdown="span">Valid only for the XLS format. When the value is true, each page of the report is on a separate spreadsheet. If false or omitted, the entire report is on a single spreadsheet. For long reports, set this argument to true, otherwise the report does not fit on a single spreadsheet and causes an error.</td>
</tr>
<tr>
<td markdown="span">`reportContainerWidth?`</td>
<td markdown="span">`Integer`</td>
<td colspan="2" markdown="span">This property specifies the width of the report container. A report specifying this parameter with integer values receives the current screen size width when the report is run.</td>
</tr>
<tr>
<td markdown="span">`baseUrl`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Specifies the base URL that the reportusesuses to load static resources such as JavaScript files. You can also set the deploy.base.url property in the .../WEB-INF/js.config.properties file to set this value permanently. If both are set, the baseUrl parameter in this request takes precedence.<br>Specifies the base URL that the report uses to load static resources such as JavaScript files.</td>
</tr>
<tr>
<td markdown="span">`attachmentsPrefix`</td>
<td markdown="span">`attachments`</td>
<td colspan="2" markdown="span">For HTML output, this property specifies the URL path to use for downloading the attachment files (JavaScript and images).</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK – The content is the requested file.</td>
<td markdown="span">400 Bad Request – When incorrect format is provided in the Get request.<br>404 Not Found – When the specified report URI is not found in the repository.</td>
</tr>
</table>

The following examples show various combinations of formats, arguments, and input controls:

- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.html (all pages)`
- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.html?page=43`
- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.pdf (all pages)`
- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/AllAccounts.pdf?page=1`
- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/EmployeeAccounts.html?EmployeeID=sarah_id`
- `http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/Cascading_multi_select_report.html? Country_multi_select=USA&Cascading_state_multi_select=WA&Cascading_state_multi_select=CA`
- http://&lt;host>:&lt;port>/jrio/rest_v2/reports/samples/reports/FirstJasper.html (all pages)
- http://&lt;host>:&lt;port>/jrio/rest_v2/reports/samples/reports/FirstJasper.html?page=5
- http://&lt;host>:&lt;port>/jrio/rest_v2/reports/samples/reports/FirstJasper.pdf (all pages)
- http://&lt;host>:&lt;port>/jrio/rest_v2/reports/samples/reports/FirstJasper.pdf?page=5
- http://&lt;host>:&lt;port>/jrio/rest_v2/reports/samples/reports/chartthemes/ChartThemesReport.pdf?chartTheme=aegean

!!! note "Note"

    JasperReports Server  JasperReports IO does not support exporting Highcharts charts with background images to PDF, ODT, DOCX, or RTF formats. When exporting or downloading reports with Highcharts that have background images to these formats, the background image is removed from the chart. The data in the chart is not affected.

## <a id="Finding_Running_Reports"></a>Finding Running Reports

The reports service provides functionality to stop reports that are running. Reports can be running from user interaction, web service calls, or scheduling. The following method provides several ways to find reports that are currently running, in case the client wants to stop them.

!!! note "Note"

    This syntax of the reports service is deprecated. See [The reportExecutions Service](reportexecutions.md).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report/`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`jobID?`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Find the running report based on its `jobID` in the scheduler.</td>
</tr>
<tr>
<td markdown="span">`jobLabel?`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Find the running report based on its `jobLabel` in the scheduler.</td>
</tr>
<tr>
<td markdown="span">`userName?`</td>
<td markdown="span">`String`</td>
<td colspan="2" markdown="span">Name of user who has scheduled a report, in the format `<username>%7C<organizationID>`. In the commercial editions, `%7C<organizationID>` is required for all users except system admins (`superuser`).</td>
</tr>
<tr>
<td markdown="span">`fireTimeFrom?`</td>
<td markdown="span">`date/time`</td>
<td rowspan="2" colspan="2" markdown="span">Date and time in the following pattern: `yyyy-MM-dd'T'HH:mmZ`. Together, these arguments create a time range to find when the running report was started. Both of the range limits are inclusive. Either argument may be null to signify an open-ended range.</td>
</tr>
<tr>
<td markdown="span">`fireTimeTo?`</td>
<td markdown="span">`date/time`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK – The content is a list of execution IDs that can be used for cancellation.</td>
<td markdown="span">404 Not Found – When the specified report URI is not found in the repository.</td>
</tr>
</table>

For security purposes, the search for running reports has the following restrictions:

- The system administrator (`superuser`) can see and cancel any report running on the server.
- An organization admin (`jasperadmin`) can see every running report. But can cancel only the reports that are started by a user of the same organization or its child organizations.
- A regular user can see every running report, but can cancel only the reports that they initiated.

## <a id="Stopping_a_Running_Report"></a>Stopping a Running Report

Use the following method to stop a running report, as found with the previous method.

!!! note "Note"

    This syntax of the reports service is deprecated. See [The reportExecutions Service](reportexecutions.md).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/<executionID>/status/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/xml`</td>
<td colspan="2" markdown="span">Either an empty instance of the ReportExecutionCancellation class or<br>`<status>canceled</status>`.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK – The content also contains:<br>`<status>canceled</status>`.</td>
<td markdown="span">204 No Content – When the specified execution ID is not found on the server, and the response body is empty.</td>
</tr>
</table>
