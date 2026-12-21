# Frequent Issues Encountered with Alerts

This section includes the list of common troubleshooting scenarios that might occur when alerts are set on the report.

## Alert fails to trigger when the data source is modified

Alert is not triggered when the data source is modified for report on which alert is set, resulting in the user not receiving any email notification. To receive an alert notification, it is necessary to fix the data source connection back to correct values.

For more information, see [Data Sources](../data-sources/index.md) section in JasperReports Server Administrator Guide.

## Alert fails to trigger when measure is edited from domain designer

Alerts is not triggered when the report measure are modified on which alert is set from domain designer, resulting in the user not receiving any email notification. To receive an alert notification, the user must edit domain and change back the report measure value to its original value and re-save it.

For more information, see Working with the Domain Designer section in JasperReports Server Data Management Using Domains Guide.

## Alert fails to trigger when the visualization type is changed

Alert is not triggered when the visualization type is changed to a different type (e.g., changing from Table report to Crosstabs report) for which the user has set an alert, resulting in the user not receiving any email notification. To receive an alert notification, the visualization type should be changed back to its original setting, that is the visualization type on which the alert was initially set.

For more information, see The Visualization Selector section in JasperReports Server User Guide.

## Alert fails to trigger when data mode is changed

Alert is not triggered when data mode is changed to a different mode. For example, if an alert is set for the Totals value of a column in a table report, and the user changes the Data Detail mode to Details, resulting in the user not receiving any email notification. To receive alert notifications, the Data Detail mode must be changed back to its original value i.e. Totals value on which the alert was initially set or edit the same alert to new threshold value.

For more information on users, see Controlling the Data Set section in JasperReports Server User Guide.

## Alert fails to trigger when the summary function is removed

Alerts is not triggered when summary data is removed. For example, if an alert is set up based on a summary function to obtain the Totals value of a column in the report, and the user removes the summary function, resulting in the user not receiving any email notification. To receive alert notifications, the summary function should be changed back to its original setting, the type on which the alert was initially set, or edit the same alert to new threshold value.

To add or remove data summaries from all columns, see the Summaries section in JasperReports Server User Guide.

## Alert fails to trigger when a user is disabled

Alert is not triggered when a user who had set an alert is disabled, resulting in the user not receiving any email notification.

To re-enable the user, click **Manage &gt; Users** on the Admin Home page.

For more information on users, see [Managing Users](../user-and-role-management/managing-users.md) section in JasperReports Server Administrator Guide.
