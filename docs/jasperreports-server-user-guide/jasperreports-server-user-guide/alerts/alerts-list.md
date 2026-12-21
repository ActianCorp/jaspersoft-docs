---
title: "List of Alerts"
---

# List of Alerts

All scheduled alerts that you have defined appear on the **View > Schedules and Alerts > Alerts** tab. You can also click the **View Alert List** icon ![](../../assets/content/resources/images/js-alert-list-blue-badge.png) of the Report title bar to view scheduled alerts in the Alerts panel.

!!! note "Note"

    Currently in the **View > Schedules and Alerts > Alerts** tab, the Alerts page is a new beta feature that might not be fully stable or supported. For more information about the Alerts beta feature, see [Admin Console Beta](https://community.jaspersoft.com/wiki/admin-console).

Typical users see only the alerts that they have defined in the **View > Schedules and Alerts > Alerts** tab. Administrators can see the alerts defined by all users in the Alerts page.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-list-open.png)
  <figcaption markdown="span">*Figure 70:* View Alert List</figcaption>
</figure>

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Alert-list-panel.png)
  <figcaption markdown="span">*Figure 71:* <a id="figure-Alert-list-panel"></a>List of Alerts in the Alerts Panel</figcaption>
</figure>

In the [above figure](#figure-Alert-list-panel), `superuser` has set two alerts for the product. If there are no alerts for a report, the Alerts panel contains a message with instructions on how to create an alert. To create an alert, see [Creating an Alert](create-alert.md).

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-list-panel-empty.png)
  <figcaption markdown="span">*Figure 72:* Empty Alerts Panel</figcaption>
</figure>

The Alerts panel shows the Alert name, the User (owner) who created the alert, and alert Actions.

The Alerts panel includes the following controls:

| Alert Panel Controls | Description |
| --- | --- |
| ![](../../assets/content/resources/images/js-alert-panel-search-icon_25x22.png) | Search the alert by alert name. |
| ![](../../assets/content/resources/images/js-alert-close-icon_17x17.png) | Clears or cancels the search term. |
| ![](../../assets/content/resources/images/js-alert-edit-pencil-icon_20x18.png) | Edits the alert. |
| ![](../../assets/content/resources/images/js-alert-trash-icon_13x16.png) | Deletes the alert. |
| ![](../../assets/content/resources/images/js-alert-previous_17x22.png) | Displays the previous page in the Alerts panel. |
| ![](../../assets/content/resources/images/js-alert-next_17x21.png) | Displays the next page in the Alerts panel. |
| ![](../../assets/content/resources/images/js-alert-row-per-page-control_162x32.png) | Displays the alert records. You can select the number of rows with alert records to view in the Alerts panel. The default value is set to 5 rows per page. |

# <a id="Searching_an_alert"></a>Searching an Alert

You can search an alert by alert name in the Alerts panel.

**To search for an alert:**

1. In the Report Viewer tool bar, click the **View Alert List** icon ![](../../assets/content/resources/images/js-view-alert-list-notification-icon_17x17.jpg). The Alerts panel opens.
2. In the Alerts panel, enter an alert name in the **Search** icon ![](../../assets/content/resources/images/js-alert-panel-search-icon_24x21.png) to search for an alert.

    !!! note "Note"

        Only the specific alert name that meets with the search criteria of the Alert name column is displayed in the Alerts panel.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-search-records.png)
  <figcaption markdown="span">*Figure 73:* List of alerts found in Alerts Panel</figcaption>
</figure>

1. If no alert name matches with your search term, then the list remains empty with a message, as shown in the following figure. Click the **Cancel** icon ![](../../assets/content/resources/images/js-alert-close-icon_16x16.png) to clear or cancel the search term.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-search-no-records.png)
  <figcaption markdown="span">*Figure 74:* No Alerts found in Alerts Panel</figcaption>
</figure>

The Alerts panel can display 5, 10, 25, or 100 alert records or row in the page. By default, five rows per page are displayed. You can change the number of rows per page to 5, 10, 25, or 100. Based on your selection, records are displayed in the Alerts panel.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-records-in-Alert-panel.png)
  <figcaption markdown="span">*Figure 75:* List of Rows in Alerts Panel</figcaption>
</figure>

The total count of records in the Alerts panel is equivalent to the number of rows selected per page.

For example, consider you want to view 10 alerts with 5 rows per page in the Alerts panel. Click the **Rows per page** to view 10 alerts in the Alerts panel. The Alerts panel displays records in two sets of pages. The first page displays five records with the total count of 1-5 rows per page. The remaining five alert records are displayed in the second page with the total count of 6-10 rows per page. For more details, see the below figure.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-total-records.png)
  <figcaption markdown="span">*Figure 76:* Row per page in Alerts Panel</figcaption>
</figure>

# <a id="Editing_an_alert"></a>Editing an Alert

You can edit an alert from the Alerts panel.

**To edit an alert**

1. Click the  **View Alert List** icon ![](../../assets/content/resources/images/js-alert-list-blue-badge.png) to view the alerts in the Alerts panel.
2. Click the **Edit** icon ![](../../assets/content/resources/images/js-alert-edit-pencil-icon_22x20.png) in the row of the alert that you want to update.

1. In the **Edit Alert** panel, modify the **Condition**, **Parameters**, **Schedule**, **Notifications**, and **Output** tabs.

    !!! note "Note"

        After editing the values, validation happens for the modified values of each tab. Click anywhere outside the field name of any tab or switch between any tabs to enable the **Apply changes** button.
2. Click **Apply changes** to save your changes or click **Cancel** to cancel the added details. On selecting **Apply changes**, the update occurs immediately and the Alerts panel opens with the list of updated alerts.
3. Click **Close** to close the Alerts panel.

# <a id="Deleting_an_alert"></a>Deleting an Alert

You can delete an alert from the Alerts panel.

**To delete an alert**

1. Click the View Alert List ![](../../assets/content/resources/images/js-alert-list-blue-badge.png) to view the alerts in the Alerts panel.
2. Click the delete icon ![](../../assets/content/resources/images/js-alert-trash-icon.png) to delete the corresponding alert. A confirmation dialog with a warning message appears to confirm if you want to delete this alert.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-alert-delete-confirm-panel.png)
  <figcaption markdown="span">*Figure 78:* Deleting Alert</figcaption>
</figure>

1. Click **Delete** to delete the alert else click **Cancel** to cancel the delete action.
2. Click **Close** to close the Alerts panel.

# Disabling Alerts Feature

**You can disable the alerting feature using the configuration, this disables alerts feature and purge existing alerts in the system.**

1. By default, the alerting feature is enabled. To disable the feature, see the steps mentioned in the Disabling the Alerts chapter of JasperReports Server Administrator Guide.

Once the alerts are disabled, you can see the below changes to the UI.

- The **View alerts** ![](../../assets/content/resources/images/view_alert_24x23.png) and **Turn-on Alert mode** buttons ![](../../assets/content/resources/images/turnOn_alert_31x28.png) gets hidden.

    ![](../../assets/content/resources/images/hidden_alertmode.png)

- The **Alerts tab** on **the Admin Console** is hidden when the Alert feature is disabled.

    ![](../../assets/content/resources/images/alerttab_adminConsole_1173x121.png)

- The **Schedules and Alerts** menu option is changed to **Schedules**.

    **Alerts tab** is hidden on **Schedules and Alerts** page.

    ![](../../assets/content/resources/images/schedule_alertpage_159x197.png)
