---
title: "Creating an OLAP View with a Mondrian Connection"
---

# <a id="administration_3813525456_1063451"></a>Creating an OLAP View with a Mondrian Connection

An OLAP view can retrieve data from a Mondrian connection. For more information on Mondrian connections, refer to [Editing a Mondrian Connection](editing_a_mondrian_connection.md#administration_3813525456_1148382).

**To create an OLAP, view with a local Mondrian connection,**

1. Click **View > Repository**.

The repository page appears.

2. In the **Folders** panel, navigate to **Organization > Organization > Analysis Components > Analysis Views**.
3. Right-click the folder and select **Add Resource > OLAP View**.

The **Name the View** page appears and prompts you to provide a name for the new view.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-NameTheView_487x227.png)
  <figcaption markdown="span">*Figure 12:* Name the View Page</figcaption>
</figure>

4. Enter a name and description for the new view. The **Resource ID** field is auto-generated when you type in the **Name** field. After it is saved, it cannot be changed.
5. Click **Next**.

The **Locate Mondrian Client Connection Source** page appears and prompts you to select or create a local Mondrian connection.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locatemondrianolapclientconnsource_486x177.png)
  <figcaption markdown="span">*Figure 13:* Locate Mondrian Client Connection Source Page</figcaption>
</figure>

6. Click either:
- **Define a Mondrian Client Connection in the next step**.
    - **Select a Mondrian Client Connection from the repository**.

Then click **Browse**, navigate to the connection you want, and click **Select**.

7. Click **Next**.

If you chose to define a new Mondrian connection, the **Set Connection Type and Properties** page appears and prompts you to define a connection.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-setconnectiontypepropertiesmondrian_488x277.png)
  <figcaption markdown="span">*Figure 14:* Set Connection Type and Properties Page</figcaption>
</figure>

8. To change the type of the connection, select a connection type from the **Type** dropdown and complete the fields. Otherwise, enter the requested information. For details see [Creating a Mondrian Connection](creating_a_mondrian_connection.md#administration_3813525456_1148375).
9. To chose a location for the connection, click **Browse**, navigate to a folder, and click **Select**.
10. Click **Next.**

The **Locate OLAP Schema** page appears and prompts you to upload an OLAP schema or select one from the repository.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locateolapschema_488x146.png)
  <figcaption markdown="span">*Figure 15:* Locate OLAP Schema Page</figcaption>
</figure>

11. Click either:
    - **Upload a Local File** to select a file from your local computer.

Then click **Browse,** navigate to select the file you want, and click **Select**.

    - **Select a resource from the Repository** to select an existing schema.

Then click **Browse**, navigate to select the schema, and click **Select**.

12. Click **Next**.

The **OLAP Schema Resource** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-OLAP-schema-details_488x291.png)
  <figcaption markdown="span">*Figure 16:* OLAP Schema Resource Page</figcaption>
</figure>

If you chose to upload a new file, the fields are editable. Enter the requested information. For details, refer to [Working with OLAP Schemas](working_with_olap_schemas.md#administration_3813525456_1148264).

13. Click **Next**.

The **Locate Data Source** page appears and prompts you to create or select a data source.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locatedatasource_487x130.png)
  <figcaption markdown="span">*Figure 17:* Locate Data Source Page</figcaption>
</figure>

14. Click either:
    - **Define a Data Source in the next step** to add a data source.
    - **Select a Data Source from the repository** to select a data source from the repository.

Then click **Browse**, navigate to the data source you want to use, and click **Select**. Click **Next** and skip to [step 18](#administration_3813525456_1131007).

15. Click **Next**.

If you chose to create a new data source, the **Set Data Source Type and Properties** page appear.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-setdatasourcetypeproperties_532x550.png)
  <figcaption markdown="span">*Figure 18:* Set Data Source Type and Properties Page</figcaption>
</figure>

16. Enter the requested information and test the connection. For details, refer to [Working with Data Sources](working_with_data_sources.md#administration_3813525456_1148226) and to the *JasperReports Server Administrator Guide*.
17. When the test succeeds, click **Next**.

If you use a commercial edition of the server, the **Locate Access Grant Definition** page appears, prompting you to set the properties for the resource.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-locateaccessgrantdefinition_401x191.png)
  <figcaption markdown="span">*Figure 19:* Locate Access Grant Definition Page</figcaption>
</figure>

18. <a id="administration_3813525456_1131007"></a>Click one of the following:
    - **Do not link an Access Grant** if you do not need to apply for data security.

Then click **Next** and skip to another [step 22](#administration_3813525456_1098267).

    - **Upload a Local File** to select a file from your local computer.

Then click **Browse,** navigate to select the file you want, and click **Select**.

    - **Select a resource from the Repository** to select an existing schema.

Then click **Browse**, navigate to select the schema, and click **Select**.

In our case, we do not need to secure the data in the view, so you will not specify an access grant schema. The next steps show you how to add a file if it’s needed.

19. Click **Next**.

The **Access Grant Resource** page appears.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-accessgrantresourcewindow_401x288.png)
  <figcaption markdown="span">*Figure 20:* Access Grant Resource Page</figcaption>
</figure>

20. If you chose to upload a new file from your computer, the fields are editable. Enter the requested information. For details, refer to [Uploading an Access Grant Schema](uploading_an_access_grant_schema.md#administration_3813525456_1156487). If you chose a file from the repository, the fields are not editable.
21. Click **Next**.

The **Define the Query** page appears and prompts you for an MDX query string.

<figure markdown="span">
  ![](../assets/content/resources/images/ja-add-view-MDXquery_401x156.png)
  <figcaption markdown="span">*Figure 21:* Define the Query Page</figcaption>
</figure>

22. <a id="administration_3813525456_1098267"></a>Enter an MDX query. For example, type:

`select {[Measures].[Unit Sales], [Measures].[Store Cost], [Measures].[Store Sales]} on columns, {([Promotion Media].[All Media], [Product].[All Products])} ON rows from Sales where ([Time].[2012].[Q4].[12])`

To learn more about writing MDX queries, refer to the reference material listed in [External Information Resources](external_information_resources.md#introduction_224486335_1029403).

23. Click **Submit**.

If the view passes validation, it is added to the repository. If you receive an error, it is likely that the problem is a typo in your query. Carefully review the query to ensure that it is valid.

24. When you have a valid OLAP view, clicking **Submit** adds it to the repository.

If the view passes validation, it is added to the repository.
