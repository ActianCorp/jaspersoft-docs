---
title: "Managing Multiple Alerts"
---

# Managing Multiple Alerts

You can use the following REST APIs to modify, pause, resume, restart, and delete multiple alerts:

- [Modifying Multiple Alerts](#Modifying_Multiple_Alerts)
- [Pausing Multiple Alerts](#Pausing_Multiple_Alerts)
- [Resuming Multiple Alerts](#Resuming_Multiple_Alerts)
- [Restarting Multiple Alerts](#Restarting_Multiple_Alerts)
- [Deleting Multiple Alerts](#Deleting_Multiple_Alerts)

## <a id="Modifying_Multiple_Alerts"></a>Modifying Multiple Alerts

Contrary to REST conventions, the alert service uses the PUT method to create an alert and the POST method to modify multiple alerts. Typical user cannot modify the alert of another user but the system admin (`superuser`) can modify the alert of all users. Organization admin (`jasperadmin`) can modify only if the users and jasperadmin belong to the same organization. To modify an existing alert definition, use the GET method to read its `alert` descriptor, modify the desired properties, then use the following POST method:

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts?id={ID_1}&id={ID_2}&...&id={ID_n)`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/alert+json`</td>
<td colspan="2" markdown="span">A complete well-formed JSON `alert` descriptor, as described in [The alert Descriptor](alerts.md#The_alert_Descriptor). It may include null properties and other default values. These are ignored when using the descriptor as input, as shown in the result of [Viewing a Alert Definition](alerts.md#Viewing_a_Alert_Definition).</td>
</tr>
<tr>
<th colspan="4" markdown="span">Options</th>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/alert+json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The response includes the complete `alerts` descriptor updated with the submitted changes.</td>
<td markdown="span">404 Not Found - When the specified `<alertId>` does not exist or the alerts are no longer active.</td>
</tr>
</table>

The following is an example of the request body for updating multiple alerts in JSON:

```
{
    "label":"Modified label",
    "isDescriptionModified":true,
    "triggerModel":{
    "simpleTriggerModel":{
            "timezone":"Europe/Helsinki",
        }
    }
    "baseOutputFilename":"Lalala"
}
```

The following is an example of the response body for the list of updated alert IDs in JSON:

```
{"alertId":[5594,5645]}
```

## <a id="Pausing_Multiple_Alerts"></a>Pausing Multiple Alerts

The following method pauses currently scheduled alert execution, also called as disabled in the user interface. Pausing keeps the alert schedule and all other details but prevents the alert from running. It does not delete the alert.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/pause/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">An array or list of alert IDs to pause. See the example below. If the body of the request is empty, or the list is empty, all alerts in the scheduler is paused.</td>
</tr>
<tr>
<td colspan="4" markdown="span">Options</td>
</tr>
<tr>
<td colspan="4" markdown="span">`accept: application/json`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The array or list of alerts that were paused. Alerts specified with the `<alertID>` do not exist and are ignored without any error.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same format, an array, or list of `alertId` elements:

```
{
    "alertsId": [
        5805
    ]
}
```

## <a id="Resuming_Multiple_Alerts"></a>Resuming Multiple Alerts

Use the following method to resume all paused alerts. On the resume of an alert any defined trigger that occurs after the time it is resumed causes the report to run again. Missed triggers that occur before the alert is resumed are never run.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/resume/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">An array or list of alert IDs to resume. See the example of request and response below. If the body of the request is empty, or the list is empty, all paused alerts are resumed.</td>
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
<td colspan="3" markdown="span">200 OK - The array or list of alerts that were resumed. Alerts specified with the `<alertID>` do not exist and are ignored without any error.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same format, an array, or list of alertId elements:

```
{
    "alertsId": [
        5805
    ]
}
```

## <a id="Restarting_Multiple_Alerts"></a>Restarting Multiple Alerts

Use the following method to rerun failed alerts. For each alert to be restarted, this method creates an immediate single-run copy of the alert, to replace the one that failed. Therefore, all alerts listed in the request body run once immediately after issuing this command. The single-run copies have a misfire policy set so that they do not trigger any further failures (MISFIRE_INSTRUCTION_IGNORE_MISFIRE_POLICY). If the single-run copies fail themselves, no further attempts are made automatically.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">POST</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/restart/`</td>
</tr>
<tr>
<th colspan="2" markdown="span">Content-Type</th>
<th colspan="2" markdown="span">Content</th>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span">An array or list of alert IDs to restart. See the example of request and response below.</td>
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
<td colspan="3" markdown="span">200 OK - The array or list of alerts that were restarted.</td>
<td markdown="span"> </td>
</tr>
</table>

The request and the response have the same format, an array, or list of alertId elements:

```
{
    "alertsId": [
        5805
    ]
}
```

## <a id="Deleting_Multiple_Alerts"></a>Deleting Multiple Alerts

Use the DELETE method to remove multiple alerts from the report. The below form deletes multiple alerts.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK - The body contains the ID of the deleted alert.</td>
<td markdown="span">404 Not Found - When the specified alert is not found in the server or the alert is no longer active.</td>
</tr>
</table>

The following is an example of the request body for deleting an alert in JSON:

```
{
    "alertsId": [
        5330,
        5350
    ]
}
```

The following is an example of the response body for deleting an alert in JSON:

```
{
    "alertsId": [
        5330,
        5350
    ]
}
```
