---
title: "List of Scheduled Jobs"
---

# <a id="running_reports_2536605942_1085751"></a>List of Scheduled Jobs

All scheduled jobs that you has defined appear on the **View > Schedules and Alerts > Schedules** tab. Typical users can see only the jobs that they have defined. Administrators can view the jobs defined by all users.

The view of the Schedules page has been improved with the newly added columns and updates to existing column names.

The Schedules page shows the following:

| Column Name | Description |
| --- | --- |
| **Job ID** | The unique identifier of a job. |
| **Job name/Description** | Name of the scheduled job and description. |
| **Resource/URL** | Repository URL of the job. |
| **Status** | The status of the job in **NORMAL**, **EXECUTING**, **COMPLETE**, **PAUSED**, **ERROR**, or **UNKNOWN** state. |
| **User** | The owner who created the job. |
| **Next run** | Filters by date and time to view the count and list of schedules that will run next at the filtered time. |
| **Last run** | Filters by date and time to view the count and list of schedules that was run last at the filtered time. |
| **Pause/Activate** | Enables or disables the job. |
| **Actions** | Edit or delete the job. |

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Schedule-Master-new-UI-page.png)
  <figcaption markdown="span">*Figure 58:* The Schedules Page</figcaption>
</figure>

In the Schedules page, you can now do the following tasks:

| Functionality | Description |
| --- | --- |
| **Sort** | You can sort any column except the Actions column in ascending or descending order. Hover on the column header and then click the sort icon ![](../../assets/content/resources/images/js-hover-arrow-scheduled-jobs.png) to view the schedules in ascending or descending order. |
| **Filter** | You can filter to find information of the scheduled jobs of the report using the **Add Filter** button. Based on the selected filter settings, the Schedules page is refreshed without effecting the other filters on the page. Select the **Reset filters** to reset the Schedules page to the default filter values. |
| **Data refresh** | You can view the latest updated date and time of new schedules. Click the data refresh icon ![](../../assets/content/resources/images/js-data-refresh_19x16.png) to refresh the scheduled job with the recent date and time. |
| **Search** | You can find a scheduled job by job name from the list of available or created schedule. Click the search icon ![](../../assets/content/resources/images/js-search-icon_18x17.png) to search by schedule job name. The search criteria show results for only those job names that match with the names available in the **Job name/Description** column. |
| **Export** | You can export the schedule jobs in CSV format. Click the export icon ![](../../assets/content/resources/images/js-export-schedule-jobs_18x17.png) to download and view the report of all the scheduled jobs. |

You can use the Schedules page's search field to find the scheduled job you want.

In the Status column, you can view the following job states:

| Job States | Description |
| --- | --- |
| **NORMAL** | The job is scheduled. The status of this job state is displayed as ACTIVE on the UI. |
| **EXECUTE** | The server is generating the output. The status of this job state is displayed as RUNNING on the UI. |
| **COMPLETE** | The server has finished running the job and output is available in the repository. |
| **PAUSED** | The job has been disabled. Click the **Pause/Activate** ![](../../assets/content/resources/images/js-toggle-icon_31x17.png) toggle switch to resume the schedule. The status of this job state is displayed as PAUSED on the UI. |
| **ERROR** | The scheduler encountered an error while scheduling or triggering the job. This does not include cases where the job is successfully triggered, but an error occurs while it runs. |
| **UNKNOWN** | The scheduler encountered an error with the job trigger. |

The Schedules page includes the following controls:

| Schedule Page Controls | Description |
| --- | --- |
| ![](../../assets/content/resources/images/js-toggle-icon_33x18.png) | **Pause/Activate** toggle switch, when enabled, the job state is set to **ACTIVE**. When disabled, the job state is set to **PAUSED**. |
| ![](../../assets/content/resources/images/js-edit-icon_22x24.png) | Edits the scheduled job. |
| ![](../../assets/content/resources/images/js-alert-trash-icon_17x22.png) | Deletes the scheduled job. When the server receives a request to delete a job that is running, the server completes running the job before deleting it. |
| ![](../../assets/content/resources/images/js-search-previous_17x21.png) | Displays the previous instance of the search term. |
| ![](../../assets/content/resources/images/js-search-next_15x16.png) | Displays the next instance of the search term. |
| ![](../../assets/content/resources/images/js-rows-per-page_170x32.png) | Displays the number of schedule records. By default, five rows per page are displayed. You can change the number of rows per page to 5, 10, 25, or 100. Based on your selection, records are displayed. The total count of records in the schedule job page is equivalent to the number of rows selected per page. |

# Viewing scheduled jobs for an individual report or dashboard

Scheduled jobs appear in the repository with the Schedule icon ![](../../assets/content/resources/images/js-Repository-icon-ScheduledItem_17x17.png) (beside the report or dashboard's name).

**To view the list of scheduled jobs for a report or dashboard**

1. Locate the report or dashboard in the repository.
2. Click the Schedule icon ![](../../assets/content/resources/images/js-Repository-icon-ScheduledItem.png) or right-click the report or dashboard, and select **Schedule** from the context menu. The Scheduled Jobs page is displayed. The Scheduled Jobs display information that is similar to the Schedules page.

!!! note "Note"

    You can filter search results for scheduled jobs in the repository using the following options: **Any schedule** (scheduled and unscheduled reports), **Scheduled**, **Scheduled by me**, or **Not scheduled**. For more information, see [Filtering Search Results](../introduction/intro-filtering-search.md).

The Scheduled Jobs page includes the following buttons:

| Button | Description |
| --- | --- |
| Back | Returns to the repository. |
| Create Schedule | Opens the Schedule tab to define a new job. |
| Run Now | Opens the scheduler to run the job immediately. See [Running a Job in the Background](schedules-background.md#running_reports_2536605942_1051841). |
| Refresh List | Refreshes the list of jobs, for example to see if a job has finished running. |

As an Excel (.XLS) format is deprecated, old scheduled jobs that export reports to Excel (XLS) or Excel Paginated (XLS Paginated) now export reports to Microsoft Excel (.xlsx) or Microsoft Excel - Paginated (.xlsx) format.

# <a id="running_reports_2536605942_1086558"></a>Editing Schedules

If the start date for a schedule has not yet passed, you can edit the schedule. After the start date for a schedule has passed, create a new schedule rather than changing the start date.

**To edit a schedule**

1. Click **View > Schedules and Alerts > Schedules**.
2. Click the Edit icon ![](../../assets/content/resources/images/js-edit-icon_30x34.png) in the row of the job that you want to update.
3. Edit the fields in the **Schedule**, **Parameters**, **Output Options**, and **Notifications** tabs.

    !!! note "Note"

        See [Creating a Schedule](schedules-job.md) section in JasperReports Server User Guide and repeat from steps 4-10.
4. Click **Save**. The update occurs immediately.

# <a id="Pausing"></a>Pausing a Job

To stop a job from running without deleting it, disable the job.

**To pause a scheduled job**

1. Click **View > Schedules and Alerts > Schedules**.
2. In the row of the job that you want to stop, disable the **Pause/Activate** toggle switch.

    !!! note "Note"

        You can resume the job by enabling the **Pause/Activate** toggle switch. When a stopped job is re-enabled, it waits until the next scheduled time to run.

# <a id="running_reports_2536605942_1086570"></a>Deleting a Job

**To delete a scheduled job**

1. Click **View > Schedules and Alerts > Schedules**.
2. Click the delete icon ![](../../assets/content/resources/images/js-alert-trash-icon.png) in the row of the job you want to delete. A confirmation dialog with a warning message is displayed to confirm if you want to delete this job.
3. Click **Delete** to delete the scheduled job or click **Cancel** to cancel the delete action.
