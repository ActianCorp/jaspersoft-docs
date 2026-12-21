---
title: "Overview of a Report Unit"
---

# <a id="adding_reports_3864650317_1164685"></a>Overview of a Report Unit

In the server, a report unit is the collection of elements used for retrieving data and formatting output. The [Anatomy of a Report Unit](#adding_reports_3864650317_1023515) shows these elements:

- The data source and the query that retrieves data for the report.
- The main JRXML that determines the layout and is the core of the report unit.
- The main JRXML defines other elements in one of the following ways:
    - Creating definitions internally
    - Referring to existing elements in the repository using the `repo:` syntax
- The input controls and other resources.

For more information about the report unit, refer to the *JasperReports Server Ultimate Guide*.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-anatomy-of-a-report-unit.png)
  <figcaption markdown="span">*Figure 135:* <a id="adding_reports_3864650317_1023515"></a>Anatomy of a Report Unit</figcaption>
</figure>
