---
title: "Edit Display Options"
---

# Edit Display Options

The **Display Options** dialog lets you control the content and appearance of the information in your view, such as cube options, drill-through options, and sort options, which are described in the following sections.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-toolbar-displayoptions_284x232.png)
  <figcaption markdown="span">*Figure 2:* Display options Dialog</figcaption>
</figure>

## Cube Options

<table markdown="1">
<tr>
<td markdown="span">Show all parent columns</td>
<td markdown="span">Displays the column headings of a given hierarchy. The following navigation table shows Product and Product Family as parent column headings.</td>
</tr>
<tr>
<td colspan="2" markdown="span">![](../assets/content/resources/images/ja-toolbar-cubeoptions1_317x83.png)</td>
</tr>
</table>

<table markdown="1">
<tr>
<td markdown="span">Show individual parent cells</td>
<td markdown="span">Displays each parent member of a given hierarchy. The following navigation table displays all parent cells for Promotion, Media and Product dimensions.</td>
</tr>
<tr>
<td colspan="2" markdown="span">![](../assets/content/resources/images/ja-toolbar-individualparent_340x251.png)</td>
</tr>
<tr>
<td markdown="span">Include member attributes</td>
<td markdown="span">Displays the member properties of the displayed hierarchy members.</td>
</tr>
</table>

## Drill-through Operations

|   |   |
| --- | --- |
| Show table below cube (on same page) | Displays the drill-through table below the navigation table. By default, the drill-through table appears in a separate browser window. |
| Hide drill-through links | Removes the hyperlinks from the fact data in measures. |
| Include only selected measures | Limits the display to only the selected measure in the drill-through table. |

## <a id="sortOptions"></a>Sort Options

The option to sort across a cube's hierarchy is also available in the form of a toolbar button ![](../assets/content/resources/images/ja-toolbar-sortacrossbutton.png). In either case, it changes the behavior of sorting across or within dimension hierarchies. In the following example, **Sort Across Hierarchy** is selected, and the Unit Sales measure is sorted in descending order across the Product hierarchy.

For more information, see the *Jaspersoft OLAP Ultimate Guide*.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-toolbar-sorthierarchy_340x101.png)
  <figcaption markdown="span">*Figure 3:* Sorting Across Hierarchy</figcaption>
</figure>

The **Display Options** dialog also provides the following options:

|   |   |
| --- | --- |
| Start sorting in descending order | Toggles the sort behavior between ascending and descending. |
| Display only the first N rows | Limits the number of rows displayed after sorting. |
