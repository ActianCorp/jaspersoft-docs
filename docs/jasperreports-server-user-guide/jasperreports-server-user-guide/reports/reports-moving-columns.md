---
title: "Navigating the Report"
---

## Moving, Resizing, and Hiding Columns

Columns are easily moved, resized, and hidden in your report.

- To move a column, click the column you want to move, then drag the column left or right into the new position. The ![](../../assets/content/resources/images/js-icon-sizer.png)indicates where the column is placed.
- To resize a column, click the column you want to resize, then drag the ![](../../assets/content/resources/images/js-icon-sizer_14x11.png) until the column is the size you want.
- To hide a column, click the column you want to hide, then move your mouse over the ![](../../assets/content/resources/images/js-icon-columnOptions.png)and select **Hide column**.

## Setting Output Scale

You can determine the display size for any report by using the report scaling options in the Report Viewer tool bar.

- Click ![](../../assets/content/resources/images/js-JIVE-icon-ZoomIn_28x27.png) to zoom in on the report.
- Click ![](../../assets/content/resources/images/js-JIVE-icon-ZoomOut_35x29.png) to zoom out on the report.
- Click ![](../../assets/content/resources/images/js-JIVE-icon-ZoomOptions_70x24.png) to open the Zoom Options drop-down menu, and select the percentage by which you want to increase or decrease the size of the displayed report.

## Using the Bookmarks Panel

When working with a report that contains bookmarks, they are displayed in a floating panel. Using this panel, you can jump to designated sections of the report.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-JIVE-Bookmarks.png)
  <figcaption markdown="span">*Figure 41:* The Bookmarks Panel</figcaption>
</figure>

- To display the Bookmarks panel, click ![](../../assets/content/resources/images/js-AdHoc-icon-bookmarks_26x26.png) in the Report Viewer tool bar.
- To jump to a bookmarked section of the report, click the name of the section in the Bookmarks panel.

# <a id="running_reports_2536605942_1088570"></a>Navigating the Report

If your report has multiple pages, you can use the pagination controls to move through the report quickly.

**To navigate the published report**

- Use ![](../../assets/content/resources/images/js-icon-previous_13x15.png)at the top of the Report Viewer to navigate to the previous page.
- Use ![](../../assets/content/resources/images/js-icon-next_13x15.png)to navigate to the next page.
- Use ![](../../assets/content/resources/images/js-icon-last.png) to go to the end of the report.
- Use ![](../../assets/content/resources/images/js-icon-first.png) to go to the beginning of the report.
- If you know the number of the page you want to view, enter the page number in the Current Page indicator box.

# <a id="running_reports_2536605942_1095038"></a>Exporting the Report

**To export the report**

1. To view and save the report in other formats, click the **Export** button.

2. Select an export format from the drop-down. The export options are listed in [Export File Types](#running_reports_2536605942_1090121).

    **<a id="running_reports_2536605942_1090121"></a>Export File Types**

    | Option | Usage |
    | --- | --- |
    | **PDF Document (.pdf)** | Choose a report template based on report size. Use the Actual Size report template for reports with dimensions less than or equal to 14400px by 14400px. See [Report Templates](reports-running-simple.md#templates) for more information. |
    | **Comma Separated Values (.csv)** | Characters outside the Latin 1 character set can cause the Excel spreadsheet to look unacceptable. Try saving the file and importing it using Excel's Import functionality. |
    | **Microsoft Word (.docx)** | Do not export reports having more than 63 columns. In Microsoft Word, you cannot create tables having more than 63 columns. |
    | **Rich Text Format (.rtf)** | It creates a large output file and, therefore, takes longer to export than PDF, for example. |
    | **OpenDocument Text (.odt)** | For best results, minimize the number of rows and columns to make sure that they don’t overlap. |
    | **OpenDocument Spreadsheet(.ods)** | Same as ODT. |
    | **Microsoft Excel - Paginated(.xlsx)** | Not recommended for exporting most tables or crosstabs. Repeats headers and footers on each page. |
    | **Microsoft Excel (.xlsx)** | Ignores page size and produces spreadsheet-like output. |
    | **Microsoft PowerPoint (.pptx)** | Each page of the report becomes a slide in the PowerPoint presentation. |
    | **Comma Separated Values - Metadata (.csv)** | If the required CSV metadata properties are set in the report, it generates a data-oriented document and provides consistent columns of data, with or without column headers on top of the document. Otherwise, an empty document is generated. It does not preserve the style and formatting information.<br>For more information about setting the CSV metadata properties, see [Exporting to CSV Format Using Report Metadata](https://jasperreports.sourceforge.net/sample.reference/jasper/index.html#csvmetadataexport). |
    | **Microsoft Excel - Metadata(.xlsx)** | If the required Excel metadata properties are set in the report, it generates a data-oriented document and provides consistent columns of data, with or without column headers on top of the document. Otherwise, an empty document is generated. It also keeps relevant data with their style and formatting information.<br>For more information about setting the Excel metadata properties, see [Exporting to XLSX Format Using Report Metadata](https://jasperreports.sourceforge.net/sample.reference/jasper/index.html#xlsxmetadataexport). |

3. Save the report in the export file format, for example PDF, or open the report in the application.  
    If you click the close![](../../assets/content/resources/images/js-Close-icon_30x25.png) while export process is running, you are prompted to confirm if you want to stop the export process.

!!! note "Note"

    You can export a report with the **Detail Chart Enabled** property as enabled or disabled. This property does not impact output formats like PDF, Excel, PPTX, etc., except the HTML output format.

# Printing Reports

You can print a report and save it to your computer as a PDF.

**To print a report**

- Hover over the Print button, and select Print.

![](../../assets/content/resources/images/print_report.png)

!!! note "Note"

    The available print format is PDF (.pdf) only.
