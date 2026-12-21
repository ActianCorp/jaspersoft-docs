# List of Alerts

All scheduled alerts that you have defined appear on the **View &gt; Schedules and Alerts &gt; Alerts** tab. You can also click the **View Alert List** icon ![](../images/js-alert-list-blue-badge-abdd28.png) of the Report title bar to view scheduled alerts in the Alerts panel.

!!! note
    **Note:**

    Currently in the **View &gt; Schedules and Alerts &gt; Alerts** tab, the Alerts page is a new beta feature that might not be fully stable or supported. For more information about the Alerts beta feature, see [Admin Console Beta](https://community.jaspersoft.com/wiki/admin-console).

Typical users see only the alerts that they have defined in the **View &gt; Schedules and Alerts &gt; Alerts** tab. Administrators can see the alerts defined by all users in the Alerts page.

![](../images/js-alert-list-open-ed0274.png)

*Figure 69: View Alert List*

![](../images/js-alert-list-panel-d63096.png)

*Figure 70: List of Alerts in the Alerts Panel*

In the above figure, `superuser` has set two alerts for the product. If there are no alerts for a report, the Alerts panel contains a message with instructions on how to create an alert. To create an alert, see [Creating an Alert](creating-an-alert/index.md).

![](../images/js-alert-list-panel-empty-b6ad8f.png)

*Figure 71: Empty Alerts Panel*

The Alerts panel shows the Alert name, the User (owner) who created the alert, and alert Actions.

The Alerts panel includes the following controls:

| Alert Panel Controls | Description |
|---|---|
| ![](../images/js-alert-panel-search-icon-25x22-bd5b7d.png) | Search the alert by alert name. |
| ![](../images/js-alert-close-icon-17x17-8ef7af.png) | Clears or cancels the search term. |
| ![](../images/js-alert-edit-pencil-icon-20x18-69ef19.png) | Edits the alert. |
| ![](../images/js-alert-trash-icon-13x16-9424b7.png) | Deletes the alert. |
| ![](../images/js-alert-previous-17x22-fc3429.png) | Displays the previous page in the Alerts panel. |
| ![](../images/js-alert-next-17x21-38f3f9.png) | Displays the next page in the Alerts panel. |
| ![](../images/js-alert-row-per-page-control-162x32-742279.png) | Displays the alert records. You can select the number of rows with alert records to view in the Alerts panel. The default value is set to 5 rows per page. |

## Searching an Alert

You can search an alert by alert name in the Alerts panel.

**To search for an alert:**

1. In the Report Viewer tool bar, click the **View Alert List** icon ![](../images/js-view-alert-list-notification-icon-17x17-c39c66.jpg). The Alerts panel opens.
2. In the Alerts panel, enter an alert name in the **Search** icon ![](../images/js-alert-panel-search-icon-24x21-eb5c38.png) to search for an alert.

    !!! note
        **Note:**

        Only the specific alert name that meets with the search criteria of the Alert name column is displayed in the Alerts panel.

    ![](../images/js-alert-search-records-2a7f26.png)

    *Figure 72: List of alerts found in Alerts Panel*

3. If no alert name matches with your search term, then the list remains empty with a message, as shown in the following figure. Click the **Cancel** icon ![](../images/js-alert-close-icon-16x16-f17c40.png) to clear or cancel the search term.

    ![](../images/js-alert-search-no-records-3ec4f2.png)

    *Figure 73: No Alerts found in Alerts Panel*

The Alerts panel can display 5, 10, 25, or 100 alert records or row in the page. By default, five rows per page are displayed. You can change the number of rows per page to 5, 10, 25, or 100. Based on your selection, records are displayed in the Alerts panel.

![](../images/js-alert-records-in-alert-panel-d954bf.png)

*Figure 74: List of Rows in Alerts Panel*

The total count of records in the Alerts panel is equivalent to the number of rows selected per page.

For example, consider you want to view 10 alerts with 5 rows per page in the Alerts panel. Click the **Rows per page** to view 10 alerts in the Alerts panel. The Alerts panel displays records in two sets of pages. The first page displays five records with the total count of 1-5 rows per page. The remaining five alert records are displayed in the second page with the total count of 6-10 rows per page. For more details, see the below figure.

![](../images/js-alert-total-records-91d3b0.png)

*Figure 75: Row per page in Alerts Panel*

## Editing an Alert

You can edit an alert from the Alerts panel.

**To edit an alert**

1. Click the  **View Alert List** icon ![](../images/js-alert-list-blue-badge-abdd28.png) to view the alerts in the Alerts panel.
2. Click the **Edit** icon ![](../images/js-alert-edit-pencil-icon-22x20-8a330e.png) in the row of the alert that you want to update.

3. In the **Edit Alert** panel, modify the **Condition**, **Parameters**, **Schedule**, **Notifications**, and **Output** tabs.

    !!! note
        **Note:**

        After editing the values, validation happens for the modified values of each tab. Click anywhere outside the field name of any tab or switch between any tabs to enable the **Apply changes** button.
4. Click **Apply changes** to save your changes or click **Cancel** to cancel the added details. On selecting **Apply changes**, the update occurs immediately and the Alerts panel opens with the list of updated alerts.
5. Click **Close** to close the Alerts panel.

## Deleting an Alert

You can delete an alert from the Alerts panel.

**To delete an alert**

1. Click the View Alert List ![](../images/js-alert-list-blue-badge-abdd28.png) to view the alerts in the Alerts panel.
2. Click the delete icon ![](../images/js-alert-trash-icon-7341ef.png) to delete the corresponding alert. A confirmation dialog with a warning message appears to confirm if you want to delete this alert.

    ![](../images/js-alert-delete-confirm-panel-73609c.png)

    *Figure 77: Deleting Alert*

3. Click **Delete** to delete the alert else click **Cancel** to cancel the delete action.
4. Click **Close** to close the Alerts panel.
