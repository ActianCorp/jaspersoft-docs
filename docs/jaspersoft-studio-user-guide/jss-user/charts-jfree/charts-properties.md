---
title: "Setting Chart Properties"
---

# <a id="jss-user_charts_505037509_1031448"></a>Setting Chart Properties

When you select a chart component in the **Design** tab, the **Properties** view shows **Hyperlinks, Chart,** and **Chart Plot** tabs, in addition to the standard **Appearance, Borders,** and **Advanced** tabs.

<figure markdown="span">
  ![](../../assets/content/resources/images/chart-properties-view.jpg)
  <figcaption markdown="span">*Figure 219:* Properties View</figcaption>
</figure>

!!! note "Note"

    For more information about setting hyperlinks, see [Anchors, Bookmarks, and Hyperlinks](../elements/anchors-bookmarks-hyperlinks.md#jss-user_report_elements_1933750212_1033059).

JasperReports Server takes advantage of only a small portion of the capabilities of the `JFreeChart` library. To customize a graph, you must write a class that implements the following interface:

`net.sf.jasperreports.engine.JRChartCustomizer`

The only method available from this interface is the following:

`public void customize(JFreeChart chart, JRChart jasperChart);`

It takes `JFreeChart` and `JRChart` objects as its arguments. The first object is used to produce the image, while the second contains all the features that you specify during the design phase that are relevant to customize the graph.
