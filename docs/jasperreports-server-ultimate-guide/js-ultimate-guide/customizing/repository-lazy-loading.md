---
title: "Customizing the JasperReports Wizard Repository Trees"
---

# <a id="top"></a>Customizing the JasperReports Wizard Repository Trees

Having a large number of resources in your repository may slow down the user session when using the JasperReports Wizard. When creating or editing a report using the wizard, JasperReports Server searches the repository for the appropriate resource types before opening the repository tree, which displays only the folders containing the found resource types but can result in a long load time if you have a large repository.

You can speed this up by enabling "lazy loading" for specific resource type trees in the UI.

Lazy loading speeds up the load time of the repository tree because JasperReports Server will not search for the resources until you browse to a folder in the tree. The repository tree displays all of the folders in the repository but only displays the appropriate resources when you open a folder. Any folder that does not contain resources that can be used by the report will appear empty.

To enable lazy loading for the JasperReports Wizard's repository trees, you will need to add a new property to the appropriate beans in the repository tree configuration files. The following table contains the configuration files and bean IDs for the JasperReports Wizard's repository trees.

**Repository Tree Configuration Files**

<table markdown="1">
<tr>
<td markdown="span">Configuration File</td>
<td markdown="span">Bean ID</td>
<td markdown="span">Repository Tree</td>
</tr>
<tr>
<td rowspan="4" markdown="span">`<js-webapp>/WEB-INF/flows/repositoryExplorerBean.xml`</td>
<td markdown="span">`inputControlResourceTreeDataProvider`</td>
<td markdown="span">Input Controls<br>(Controls &amp; Resources page)</td>
</tr>
<tr>
<td markdown="span">`jrxmlTreeDataProvider`</td>
<td markdown="span">JRXML Files<br>(Set Up the Report page)</td>
</tr>
<tr>
<td markdown="span">`queryTreeDataProvider`</td>
<td markdown="span">Query<br>(Locate Query page)</td>
</tr>
<tr>
<td markdown="span">`fileResourceTreeDataProvider`</td>
<td markdown="span">File Resources<br>(Controls &amp; Resources page)</td>
</tr>
<tr>
<td markdown="span">`<js-webapp>/WEB-INF/flows/repositoryExplorerProBean.xml`</td>
<td markdown="span">`proDsTreeDataProvider`</td>
<td markdown="span">Data Source<br>(Link a Data Source to the Report page)</td>
</tr>
</table>

**To enable "lazy loading" for your repository**

1. Open the repository tree configuration file you want to edit.
2. Locate the bean for the repository tree for which you want to enable lazy loading.
3. Add the following line to the bean:

```
<property name="lazy" value="true" />
```

4. Save the modified file and restart the application server to see changes.
