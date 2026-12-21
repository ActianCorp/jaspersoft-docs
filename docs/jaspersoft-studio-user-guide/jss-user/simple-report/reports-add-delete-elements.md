---
title: "Adding and Deleting Report Elements"
---

# <a id="jss-user-basicreport_293982575_1024093"></a>Adding and Deleting Report Elements

You can add and delete fields and other elements to your report.

## Adding Fields to a Report

**To add fields to an already created report**

1. Select the main node of the report from the Outline view.
2. Select the **Report** tab in the Properties view and click the **Edit query, filter and sort options** button in the Dataset section.

<figure markdown="span">
  ![](../../assets/content/resources/images/Dataset-section-in-Properties-view.png)
  ![](../../assets/content/resources/images/Dataset-and-Query-Dialog.png)
  <figcaption markdown="span">*Figure 7:* Dataset section in Properties view</figcaption>
</figure>

3. Add more fields by clicking the **Read Fields** button. All the fields discovered are added as new fields in the report.

!!! note "Note"

    You can also change your query in the same dialog. If a new query discovers fewer fields than used in the existing report, the fields not included the new query are removed from your report.

4. Click **OK** to return to the Design tab.
5. Expand **Fields** in the Outline view to see all the fields now available for your report.

<figure markdown="span">
  ![](../../assets/content/resources/images/fields-added.png)
  <figcaption markdown="span">*Figure 9:* Fields</figcaption>
</figure>

6. To add a field to your report, click the field and drag it into the **Design**.

When the field object is dragged inside the detail band, Jaspersoft Studio creates a text field element and sets the text field expression for that element.

## Deleting Fields

To delete a field from a report, right-click the field in the **Design** and select **Delete**.

## Adding Other Elements

To add other elements, such as lines, images, or charts, drag the element from the palette into the **Design**. See [Inserting Elements](../elements/elements-inserting-selecting-postioning.md#jss-user_report_elements_1933750212_1024888) for more information.
