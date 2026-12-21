---
title: "Creating a Dashboard"
---

# Creating a Dashboard

This section describes the creation of a simple dashboard.

!!! note "Note"

    To add a report or Ad Hoc view to a dashboard, you must have permission to view those elements.

**To create a simple dashboard**

1. Click **Create > Dashboard**. The Dashboard Designer appears, displaying the list of available content and the canvas.
2. In the **Existing Content** section of the **Available Content** panel, find report 16. Interactive Sales Report.
3. Click and drag the report onto the Dashboard Canvas.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Dashboard-AddReport-Print-_600x236.png)
  <figcaption markdown="span">*Figure 22:* Dragging report onto Dashboard Canvas</figcaption>
</figure>

1. In **Available Content**, find 04. Product Results by Store Type Report.

2. Click and drag the report onto the canvas, until the left half of the Interactive Sales Report turns blue.

    The Product Results by Store Type Report appears on the canvas, next to the Interactive Sales Report. Both report dashlets are sized to fit side-by-side on the canvas.

3. Select the Product Results by Store Type Report dashlet, the dashlet settings displays in the settings panel.

4. Use the **Scale report to fit** dropdown to select **Dashlet**.

    The resized Product Results by Store Type Report now displays the entire crosstab in the dashlet.

5. Click and drag the report 05. Accounts Report onto the canvas, until the lower half of the Interactive Sales Report turns blue.

    The Accounts Report is placed under the Interactive Sales Report, and both dashlets are resized to fit on the right half of the canvas.

6. Go to the **Dashboard Settings** on the settings panel.

7. Click the **Show borders** switch under **Dashlet**  settings to turn the setting off.

    In [Simple Dashboard Canvas with three reports](#CanvaswithThreeReports) you can see how the dashboard canvas looks at this point.

    <figure markdown="span">
      ![](../../assets/content/resources/images/js-Dashboard-Example-ThreeReportCanvas-Print-_600x238.png)
      <figcaption markdown="span">*Figure 23:* <a id="CanvaswithThreeReports"></a>Simple Dashboard Canvas with three reports</figcaption>
    </figure>

8. Click the **Editing** button and select **Viewing** to preview the dashboard.

    The end user view of the dashboard appears.

9. Click the **Viewing** button and select **Editing** to return to the designer.

10. Click ![](../../assets/content/resources/images/js-DomainDesigner-icon-save-menu.png), then select **Save Dashboard**.

11. In the Save As window, change the default name, New Dashboard to `Sales Dashboard` and locate a folder, such as the /Dashboards folder.

12. Click **Save**.

    !!! note "Note"

        You can include a report with the **Detail Chart Enabled** property as enabled or disabled in the dashboard.
