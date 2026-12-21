---
title: "Interactively Filtering Report Output"
---

# Interactively Filtering Report Output

If the report output contains more information than you want, interactively filter it to display just what you need. You conditionally filter the report output by first selecting the column to use as a basis for filtering. Next, you enter a filter condition, then a value for comparison. The server compares each field of the column to the value that meets the condition. In [Interactive Filtering Conditions](#running_reports_2536605942_1089178) you can see the conditions available for each type of column: numeric, date, and text.

**<a id="running_reports_2536605942_1089178"></a>Interactive Filtering Conditions**

| Numeric | Date | Text |
| --- | --- | --- |
| Equals | Equals | Equals |
| Does not equal | Is not equal to | Is not equal to |
| Greater than | Is between | Contains |
| Greater than or equal to | Is not between | Does not contain |
| Less than | Is on or before | Starts with |
| Less than or equal to | Is before | Does not start with |
| Is between | Is on or after | Ends with |
| Is not between | Is after | Does not end with |

**To interactively filter report data**

1. As you run the type of report shown in [Output of the Accounts Report](reports-running-simple.md#running_reports_2536605942_1059818), click the column you want to use for filtering the report. Continuing with the example in [Running or Creating a Simple Report](reports-running-simple.md#running_reports_2536605942_1094323), click the **Phone** column in the Accounts report.
2. Click the ![](../../assets/content/resources/images/js-icon-filter.png).   
    The **Filter column** dialog appears, as shown in [Filter Column Dialog](#running_reports_2536605942_1088794). By default, **Show all rows** is selected.
3. To build your filter, click the radio button to select **Show only rows where**.   
    The comparison operator dropdown and value entry box become active.

1. Select a comparison operator from the dropdown. For example, select **Starts with** to compare phone numbers starting with certain numbers.

2. Enter a value for comparison with the data in the column. For example, enter the area code: `408-`.

    <figure markdown="span">
      ![](../../assets/content/resources/images/js-Report-IV-Filter.png)
      <figcaption markdown="span">*Figure 39:* <a id="running_reports_2536605942_1088794"></a>Filter Column Dialog</figcaption>
    </figure>

3. Click **OK**.   
    The view of the report changes to show the filtered output. For example, now the Accounts Report only shows accounts in the 408 area code.

    <figure markdown="span">
      ![](../../assets/content/resources/images/js-filteredReport_550x228.png)
      <figcaption markdown="span">*Figure 40:* Filtered Report Shows Only Accounts in Area Code 408</figcaption>
    </figure>

    A small star icon appears in the heading of the filtered column, to the right of the heading text.

4. To clear the filter indicator and once again display all the accounts, reopen the Filter column dialog and select **Show all rows**, then click **OK**.
