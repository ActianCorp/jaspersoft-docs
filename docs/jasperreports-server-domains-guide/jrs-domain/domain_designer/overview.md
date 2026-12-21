---
title: "Overview of the Domain Designer"
---

# Overview of the Domain Designer

The Domain Designer is a tool for defining the components of a Domain. Tabs let you choose schemas and tables in your data source, join tables, pre-filter data, and choose the data to present to report creators and users. You can also create calculated fields and derived tables, and upload text files to translate static text or apply security to the Domain.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-DomainDesigner-supermart-data-management.png)
  <figcaption markdown="span">*Figure 2:* User Interface of the Domain Designer</figcaption>
</figure>

The following image shows the UI of the Domains Designer when you select a Trino-based data source.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-DomainDesigner-ui-trino.png)
  <figcaption markdown="span">*Figure 3:* User Interface of the Domain Designer for a Trino-based data source</figcaption>
</figure>

## Domain Designer Tabs

Use the tabs at the top of the Domain Designer to view and edit various aspects of the design. To navigate among tabs, click a tab name at the top of the Domain Designer:

- Data Management tab: Select schemas and tables you want to use in the Domain, including tables you refer to but might not want to expose. See [The Data Management Tab](data-management.md) for more information.
- Joins tab: Define joins between any included tables and/or derived tables. See [The Joins Tab](joins-tab.md) for more information.
- Pre-filters tab: Set conditions on field values to limit the data accessed through the Domain. See [The Pre-filters Tab](prefilters-tab.md) for more information.
- Data Presentation tab: Create sets that specify tables, columns, and items to expose to users. Optionally define or change display properties, such as names and descriptions. See [The Data Presentation Tab](presentation-tab.md) for more information.
- Security tab: Create or upload files in the security file. See [The Security Tab](security-tab.md) for more information.
- Locales tab: Upload locale bundles for translating elements of the Domain. See [The Locales Tab](locales-tab.md) for more information.

All tabs except the Security and Locales have at least two panels, from left to right:

- **Data Structure** panel, which displays the schemas, tables, columns, and joins available on the current tab. Use the search bar at the top of the Data Structure tab to locate a Domain element. Not all elements are available on all tabs.
- A design panel on the right, with a working area specific to the current task. In some cases, the design panel is divided into sub-panels.

## Domain Designer Tool Bar

Use the icons on the tool bar to create derived tables and calculated fields, change the data source, save the Domain, and import and export Domain design files.

**Domain Designer Tool Bar Icons**

| Icon | Name | Description |
| --- | --- | --- |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-kebab.png) | More | Click to choose one of the following:<br>- Create a global constant field<br>- Create a derived table<br>- Choose a different data source or reload data from your existing data source<br>- Clear all data in the Domain |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-save-menu.png) | Save | Place the cursor over this icon to display a menu of options for saving the Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-export.png) | Export | Click this icon to export a Domain design file. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-import.png) | Import | Click this icon to import a Domain design file. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-undo.png) | Undo | Click this icon to undo the most recent action. |
| ![](../../assets/content/resources/images/js-DomainDesigner-redo.png) | Redo | Click this icon to redo the most recently undone action. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-undo-all.png) | Undo All | Click this icon to revert the Domain to its state when you last saved. |
| ![](../../assets/content/resources/images/js-Close-icon.png) | Close Domain | Click this icon to close the Domain and return to the previous screen. |

Before you can save the design, you must add at least one table to the Domain. The ![](../../assets/content/resources/images/js-DomainDesigner-icon-save-menu.png) button on the tool bar validates the design and saves it in the location you specify. For more information, see [Domain Validation](../advanced_domains/modifying_a_domain.md#Domain_Validation). After saving a Domain, you can continue modifying it using the Domain Designer.

## The Data Structure Panel

The **Data Structure** panel contains a hierarchical view of the available schemas, tables, columns, and joins. The available elements and the layout depend on the current tab. A search bar lets you search for items in the panel by name.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-DomainDesigner-data-structure-manage.png)
  ![](../../assets/content/resources/images/js-DomainDesigner-data-structure-joins.png)
  <figcaption markdown="span">*Figure 4:* Examples of Data Structure panel on Data Management and Joins tabs</figcaption>
</figure>

The following image shows the UI of the Domains Designer when you select a Trino-based data source to create the domain.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-DomainDesigner-data-structure-joins-manage-trino.png)
  <figcaption markdown="span">*Figure 5:* Examples of Data Structure panel on Data Management and Joins tabs for a Trino-based data source</figcaption>
</figure>

The following icons to indicate element type can appear on the **Data Structure** panel or elsewhere in the Domain Designer:

| Icon | Description |
| --- | --- |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Database.png) | The data source for the Domain. There is only one data source for a Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Schema.png) | A database schema that has been added to the Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-AttributeSchema.png) | A database schema that has been added using an attribute for the schema name. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Table.png) | A table that has been added to the Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Column.png) | A column (field) in the Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-ConstantFields.png) | Constant Fields. Only appears if you have created one or more constant calculated fields. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-CalcField.png) | A calculated field or constant field that has been added to the Domain. Constant fields appear under the Constant Fields node; other calculated fields appear under the join or table where they were created. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-DerivedTables.png) | Derived Tables. Only appears if you have created one or more derived tables. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-DerivedTable.png) | A derived table that has been added to the Domain. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-JoinTree.png) | A join tree. A Domain may contain many join trees, but when a user creates an Ad Hoc view from a Domain, they can only select one join tree to use in the view. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-DataIsland.png) | A data island. A data island contains the tables and columns from a specific join tree that you have chosen to expose to users. Data Islands are only visible on the Data Presentation tab. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Set.png) | A set, that is, a named collection of items grouped together for ease of use in the Ad Hoc Editor. Sets are visible only on the Data Presentation tab. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-Item.png) | An item, that is, the representation of a database field or a calculated field along with its display name and formatting properties. Items are visible only on the Data Presentation tab. Items can be grouped in sets and are used in the creation of Ad Hoc views. |
| ![](../../assets/content/resources/images/js-DomainDesigner-icon-catalog.png) | A catalog that has been added to the Domain (only for Domains that are created from a Trino data source). |

The following icons represent items on the **Data Presentation** tab. An item is the representation of a database field or a calculated field along with its display name and formatting properties. Items can be grouped in sets and are used in the creation of Ad Hoc views.

| Icon | Description |
| --- | --- |
| ![](../../assets/content/resources/images/js-icon-boolean-field.png) | Boolean field |
| ![](../../assets/content/resources/images/js-icon-boolean-measure.png) | Boolean measure |
| ![](../../assets/content/resources/images/js-icon-calculated-field.png) | calculated field |
| ![](../../assets/content/resources/images/js-icon-calculated-measure.png) | calculated measure |
| ![](../../assets/content/resources/images/js-icon-date-field.png) | date field |
| ![](../../assets/content/resources/images/js-icon-date-measure.png) | date measure |
| ![](../../assets/content/resources/images/js-icon-numeric-field.png) | numeric field |
| ![](../../assets/content/resources/images/js-icon-numeric-measure.png) | numeric measure |
| ![](../../assets/content/resources/images/js-icon-string-field.png) | string field |
| ![](../../assets/content/resources/images/js-icon-string-measure.png) | string measure |
