# Working with OLAP Objects in the Repository

OLAP views rely on several other types of objects in the repository. This section describes their creation and maintenance, including:

- [Working with Data Sources](working-with-data-sources.md)
- [Working with OLAP Schemas](working-with-olap-schemas/index.md)
- [Working with Mondrian Connections](working-with-mondrian-connections/index.md)
- [Working with XML/A Connections](working-with-xml-a-connections/index.md)
- [Working with XML/A Sources](working-with-xml-a-sources/index.md)
- [Working with Access Grant Definitions](working-with-access-grant-definitions/index.md)

    !!! note
        !!! note
            An OLAP view references most of these objects indirectly. The same holds true for Ad Hoc views. For example, an OLAP schema is a part of a Mondrian connection. The OLAP view refers to the Mondrian connection that in turn refers to the schema. The following figures can help you understand how the objects relate:
        - **•** [Anatomy of an OLAP View](../administering-olap-views/overview-of-an-olap-view.md)
        - **•** [Anatomy of a Mondrian Connection](working-with-mondrian-connections/index.md)
        - **•** [Anatomy of an XML/A Connection](working-with-xml-a-connections/index.md)
        - **•** [Anatomy of an XML/A Source](working-with-xml-a-sources/overview-of-xml-a-sources.md)

The repository objects described in this section are also used by Ad Hoc views that return OLAP data. Such views are created against OLAP client connections (Mondrian or XML/A) using the Ad Hoc Editor. For more information on Ad Hoc views, refer to the *JasperReports Server User Guide*.
