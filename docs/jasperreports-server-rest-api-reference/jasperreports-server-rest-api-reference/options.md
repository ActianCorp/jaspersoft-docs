---
title: "The options Service"
---

# The options Service

This chapter describes the `rest_v2/reports/options` service. Report options are sets of input control values that are saved in the repository. A report option is always associated with a report.

A report option contains input control values that you can read and modify with the `inputControls` service. Therefore, you should use the methods of the `options` service to create and list report option resources in the repository, and use the methods of the `inputControls` service to view and modify the values contained in a report option. For more information, see [The inputControls Service](inputcontrols.md).

This chapter includes the following sections:

- [Listing Report Options](#Listing_Report_Options)
- [Creating Report Options](#Creating_Report_Options)
- [Updating Report Options](#Updating_Report_Options)
- [Deleting Report Options](#Deleting_Report_Options)

## <a id="Listing_Report_Options"></a>Listing Report Options

The following method retrieves a list of report options summaries. The summaries give the name of the report options, but not the input control values that are associated with it.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report/options/`</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The content is a JSON object that lists the names of the report options for the given report.</td>
<td markdown="span">404 Not Found - When the specified report URI is not found in the repository.</td>
</tr>
</table>

The body of the response contains the labels of the report options, for example:

```
{
  "reportOptionsSummary": [{
    "uri": "/reports/samples/Options",
    "id": "Options",
    "label": "Options"
  },
  {
    "uri": "/reports/samples/Options_2",
    "id": "Options_2",
    "label": "Options 2"
  }]
}
```

## <a id="Creating_Report_Options"></a>Creating Report Options

The following method creates a report option for a given report. A report option is defined by a set of values for all the report’s input controls.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report/options?<arguments>`</td>
</tr>
<tr>
<th markdown="span">Argument</th>
<th markdown="span">Type/Value</th>
<th colspan="2" markdown="span">Description</th>
</tr>
<tr>
<td markdown="span">`label`</td>
<td markdown="span">string</td>
<td colspan="2" markdown="span">The name to give the new report option.</td>
</tr>
<tr>
<td markdown="span">`overwrite?`</td>
<td markdown="span">true / false</td>
<td colspan="2" markdown="span">If set to true, any report option with the same label is replaced.<br>If set to false or omitted, any report option with the same label will not be replaced.</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that lists the input control selections. See the example below.</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The content is a JSON object that describes the new selection of input control values.</td>
<td markdown="span">404 Not Found - When the specified report URI is not found in the repository.</td>
</tr>
</table>

In this example, we create options for the sample report named `Cascading_multi_select_report`:

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/Cascading_multi_select_report/options?label=MyReportOption`

With the following request body:

```
{
   "Country_multi_select":["Mexico"],
   "Cascading_state_multi_select":["Guerrero", "Sinaloa"]
}
```

When successful, the server responds with a JSON object that describes the new report options, for example:

```
{
  "uri":"/reports/samples/MyReportOption",
  "id":"MyReportOption",
  "label":"MyReportOption"
}
```

## <a id="Updating_Report_Options"></a>Updating Report Options

Use the following method to modify the values in a given report option. You can also use the methods of the `inputControls` service to view and modify the values contained in a report option. For more information, see [The inputControls Service](inputcontrols.md).

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">PUT</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report/options/<optionID>/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">A JSON object that lists the input control selections. See the example below.</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK</td>
<td markdown="span">404 Not Found - When the specified report URI is not found in the repository.</td>
</tr>
</table>

For example, we change the report option we created in [Creating Report Options](#Creating_Report_Options) with the following header:

`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/reports/samples/Cascading_multi_select_report/options/MyReportOption`

And the following request body:

```
{
   "Country_multi_select":["USA"],
   "Cascading_state_multi_select":["CA", "WA"]
}
```

## <a id="Deleting_Report_Options"></a>Deleting Report Options

Use the following method to delete a given report option.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/path/to/report/options/<optionID>/`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK</td>
<td markdown="span">404 Not Found - When the specified report URI is not found in the repository.</td>
</tr>
</table>
