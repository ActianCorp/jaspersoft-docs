---
title: "Editing a Mondrian Connection"
---

# <a id="administration_3813525456_1148382"></a>Editing a Mondrian Connection

You can change the connection name, schema, data source, and access grant definition in a Mondrian connection.

**To edit a Mondrian connection**

1. In the **Search** field, enter the name (or partial name) of the Mondrian connection you want to edit, and click the Search icon. For example, enter a **foodmart**.

The repository appears and displays objects that match the text you entered.

2. Right-click the Mondrian connection that you want to edit and click **Edit**.

The **Set Connection Type and Properties** page appears with the fields populated.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-setconnectiontypepropertiesmondrian_488x277.png)
  <figcaption markdown="span">*Figure 40:* Set Connection Type and Properties Page</figcaption>
</figure>

3. Change values as necessary and click **Next**.

The **Locate OLAP Schema** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locateolapschema_486x145.png)
  <figcaption markdown="span">*Figure 41:* Locate OLAP Schema Page</figcaption>
</figure>

You can either accept the existing file or replace it. If you replace the file, you can either upload a new file or select one from the repository.

4. To accept the existing file, click **Next**.
5. To replace the file, either:
    - Click **Upload a Local File** and click **Browse** to upload a new schema from your local computer.
    - Click **Select a resource from the Repository**, click **Browse**, and navigate the repository to the schema you want to use. Then click **Select**.
6. Click **Next**.

The **OLAP Schema Resource** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-accessgrantresource_488x292.png)
  <figcaption markdown="span">*Figure 42:* OLAP Schema Resource</figcaption>
</figure>

7. If you chose to upload a new file, enter a name and description for it.

If you accepted the existing file or selected one from the repository, the fields are not editable.

8. Click **Next**.

The **Locate Data Source** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locatedatasource_487x130.png)
  <figcaption markdown="span">*Figure 43:* Locate the Data Source</figcaption>
</figure>

You can either accept the existing data source or replace it. If you replace it, you can either define a new data source or select one from the repository.

9. To accept the existing data source, click **Next**.
10. To replace the data source, either:
    - Click **Define a Data Source in the next step**.
    - Click **Select a Data Source from the Repository**, click **Browse**, and navigate the repository to locate the data source you want to use. Then click **Select**.
11. Click **Next**.

If you accepted the existing data source, or if you selected a data source from the repository, that connection is used. Clicking **Next** displays the **Locate Access Grant** page.

If you chose to define a new data source, the **Set Data Source Type and Properties** page appear.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-setdatasourcetypeproperties_399x412.png)
  <figcaption markdown="span">*Figure 44:* Set Data Source Type and Properties Page</figcaption>
</figure>

12. Enter the requested information, For details on defining data sources, refer to [Working with Data Sources](working_with_data_sources.md#administration_3813525456_1148226) and to the *JasperReports Server Administrator Guide*.

!!! note "Note"

    Test the new data source to ensure it works properly.

13. Click **Submit**.

The **Locate Access Grant Definition** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locateaccessgrantdefinition_401x191.png)
  <figcaption markdown="span">*Figure 45:* Locate Access Grant Definition Page</figcaption>
</figure>

14. Click one of the following options:
    - **Do not link an Access Grant**. Click **Next** and skip [step 17](#administration_3813525456_1151360).
    - **Upload a Local File**. Click **Browse** to select a different local file.
    - **Select a resource from the Repository**. Click **Browse** to select a different file in the repository.
15. Click **Next**.

If you chose to secure the data, the **Access Grant Resource** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-accessgrantresourcewindow_401x288.png)
  <figcaption markdown="span">*Figure 46:* Access Grant Resource Page</figcaption>
</figure>

16. If you upload a new AGXML file, enter the requested information. For details, refer [Uploading an Access Grant Schema](uploading_an_access_grant_schema.md#administration_3813525456_1156487). If you select a resource from the repository, the fields are not editable.
17. <a id="administration_3813525456_1151360"></a>Click **Submit**.

The updated connection appears in the repository.
