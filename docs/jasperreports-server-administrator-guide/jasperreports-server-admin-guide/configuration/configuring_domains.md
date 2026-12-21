---
title: "Configuring Domains"
---

# <a id="top"></a>Configuring Domains

Advanced uses of Domains may consider these configurations:

- [Disabling the Domain Validation Check](#Disabling_the_Domain_Validation_Check)
- [Setting the Level of Referential Integrity](#Setting_Referential_Integrity)
- [Optimizing Snowflake Schema Joins](#Optimizing_Snowflake_Schema_Joins)

When you use Domains with certain database constructs, you may need to configure JasperReports Server:

- [Enabling Oracle Synonyms](#Enabling_Oracle_Synonyms)
- [Enabling CLOB Fields](#Enabling_CLOB_Fields)
- [Enabling Proprietary Types](#Enabling_Proprietary_Types)
- [Extending JDBC Type Mapping](#Extending_JDBC_Type_Mapping)
- [Accessing Materialized Views](#Accessing_Materialized_Views)
- [Modifying Domain Calculated Field Variable Behavior](#Modifying_Domain_Calculated_Field_Variable_Behavior)

## <a id="Disabling_the_Domain_Validation_Check"></a>Disabling the Domain Validation Check

By default, JasperReports Server validates a Domain against its data source to ensure that the Domain design maps properly to the underlying tables. This validation occurs when a Domain design file is uploaded to the server. If your data source is very large and complex, this validation can take time. If the validation takes too long, you can disable it. In this case, JasperReports Server assumes the Domain design is valid, and simply uploads it without the check.

To disable the validation edit the following configuration file:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring Domain Validation Check</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-semanticLayer.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`skipDomainDatabaseValidation`</td>
<td markdown="span">`slConfig`</td>
<td markdown="span">Set this property to `TRUE` to disable the validation check.</td>
</tr>
</table>

!!! note "Note"

    If the tables and fields referenced in the Domain design don't exist in the data source when `skipDomainDatabaseValidation` is set to `TRUE`, the **Domain** wizard won't detect the problem, but the **Choose Data** wizard returns errors when your end users work with the Domain.

## <a id="Setting_Referential_Integrity"></a>Setting the Level of Referential Integrity

Referential integrity  is the verification process that occurs when opening an Ad Hoc view or a report that is based on a Domain. The server checks that all fields and measures referenced by the view or the report match those defined in the Domain. This ensures that out-of-date views or reports cannot be run if they rely on items in the Domain that were modified or removed.

In practice, when you modify a Domain to remove fields or measures, you must also modify all Ad Hoc views that depend on those fields and measures, and you must regenerate any reports based on those views. In case you don't, referential integrity will give an error so that the user knows why the report did not run, instead of failing at runtime or showing empty data. When opening an Ad Hoc view that has similar referential integrity errors, the server displays a list of missing fields and measures and prompts you to removes the items so the view is coherent when it opens.

However, in cases where Domain security makes a field unavailable to a user, this will also be detected as a referential integrity error upon opening a view or running a report. Some views and their corresponding reports may be designed for multiple users with different security access to data, and you intend to display the report with blank or zero in place of certain data. In such cases, you should change the default setting for referential integrity so that users can open views and run reports without causing an error.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring Referential Integrity</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-adhoc-dataStrategy.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Default</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`checkSourcesInStrictMode`</td>
<td markdown="span">`true`</td>
<td markdown="span">By default (when true) when opening an Ad Hoc view, any mismatch between its fields and those in the Domain it references trigger a missing data dialog in the Ad Hoc editor and prompt the user to remove those fields.<br>When this configuration is set to false, the following referential integrity errors are allowed:<br>- The item's table ID or join ID does not match the one in the Domain, provided its unique item ID still matches one in another set or subset.<br>- The item's type does not match the one in the Domain, provided the item is not used in any filter, calculated field, or summary function that is incompatible with the altered type.<br>Referential integrity issues that do not meet these criteria will still trigger a missing data dialog in the Ad Hoc editor, even if this setting is false. For example, if an aggregation on a numerical field in the view is set to Average, but the field in the Domain is now a string, an error is triggered because strings cannot be averaged.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">The item's table ID or join ID does not match the one in the Domain, provided its unique item ID still matches one in another set or subset.</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">The item's type does not match the one in the Domain, provided the item is not used in any filter, calculated field, or summary function that is incompatible with the altered type.</td>
</tr>
<tr>
<td markdown="span">`skipCheckSourcesForViews`</td>
<td markdown="span">`false`</td>
<td markdown="span">When rendering an Ad Hoc view based on a Domain, the server checks that all fields and measures in the view match those of the Domain. By default (when this setting is false), if there missing fields, the sever will display an error and not display the view.<br>When this setting is true, the server will render the view even if some fields are missing for any reason, for example if they are hidden due to security in the Domain. This setting is more permissive of referential integrity errors than `checkSourcesInStrictMode` above.</td>
</tr>
<tr>
<td markdown="span">`skipCheckSourcesForReports`</td>
<td markdown="span">`false`</td>
<td markdown="span">When running a report based on an Ad Hoc view based on a Domain, the server checks that all fields and measures in the report match those of the Domain. By default (when this setting is false), if there is a mismatch, the sever will display an error and not run the report.<br>When this setting is true, the server will run the report with missing fields and the result depends on the severity of any mismatch. Fields that are hidden due to security in a properly designed report will appear blank or zero. A report where the missing field leads to a computation error will cause the running report to fail.</td>
</tr>
</table>

!!! note "Note"

    If you change the referential integrity settings in order to allow certain reports to work with Domain security, you should make sure those reports work as intended for all users and ensure all other reports run correctly. If you later remove fields or measures from your Domains, you should also be diligent in manually updating all views and reports that depend on those Domains.

## <a id="Optimizing_Snowflake_Schema_Joins"></a>Optimizing Snowflake Schema Joins

When creating a Domain on top of a snowflake schema, the default joins generated when using the Domain in the Ad Hoc Editor may take a long time and include dimensions not used in the report. For example, a schema with over a hundred dimension tables mostly connected to a subset of 5-10 fact tables may cause such behavior. The following setting can be enabled to optimize the joins generated for such a snowflake database schema. The default setting has better performance in the more common cases with fewer tables.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring Domain Join Optimization</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-semanticLayer.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`specialOptimizationOn`</td>
<td markdown="span">`graphOperations` <br></td>
<td markdown="span">The default setting of `false` handles typical cases of Domains based on 10-100 tables. For snowflake schemas that typically have 100 or more tables, or for database topologies that cause slow join performance in Ad Hoc views, set this property to `true` to optimize the joins in the Ad Hoc Editor.</td>
</tr>
</table>

## <a id="Enabling_Oracle_Synonyms"></a>Enabling Oracle Synonyms

By default, Domains can't access synonyms in an Oracle database. Settings to enable them vary depending on your application server. The settings shown here apply to Apache Tomcat. Your application server may require different values. Set the following property to enable Oracle synonyms on Tomcat. If you access your Oracle database through JNDI, you also need to configure the JNDI connection.

Be aware that the Oracle metadata service is significantly slower when synonyms are in scope.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Enabling Oracle Synonyms</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`includeSynonymsForOracle`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">Set the value to true:<br>`<value>true</value>`</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../META-INF/context.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`accessToUnderlyingConnectionAllowed`</td>
<td markdown="span">`<Resourcename="jdbc/oracle"...` <br></td>
<td markdown="span">If you use JNDI, add the following property:<br>`accessToUnderlyingConnectionAllowed="true"`</td>
</tr>
</table>

## <a id="Enabling_CLOB_Fields"></a>Enabling CLOB Fields

Support for CLOB (Character Large Object) fields is dependent on your database and must be enabled manually. If you want to access CLOB fields in JasperReports Server, set the following options according to your database.

The Oracle JDBC driver implementation uses the `CLOB` JDBC type for CLOB fields.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">CLOB Support for Oracle</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`jdbc2JavaTypeMapping`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">This property contains a map of database field types to Java types. Find the line for CLOB that is commented out:<br><code>&lt;&#33;--entry key="CLOB" value=""/--&gt;</code><br>Modify it as follows:<br><code>&lt;entry key="CLOB" value="java.lang.String"/&gt;</code></td>
</tr>
</table>

The MySQL JDBC driver implementation uses either the `CLOB` JDBC type, the `LONGVARBINARY` JDBC type, or both to represent CLOB fields, depending on their length.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">CLOB Support for MySQL</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`jdbc2JavaTypeMapping`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">This property contains a map of database field types to Java types. Find the following lines:<br><code>&lt;&#33;--entry key="CLOB" value=""/--&gt;<br>&lt;&#33;--entry key="LONGVARBINARY" value=""/--&gt;</code><br>And modify them as follows:<br><code>&lt;entry key="CLOB" value="java.lang.String"/&gt;<br>&lt;entry key="LONGVARBINARY" value="java.lang.String"/&gt;</code></td>
</tr>
</table>

!!! note "Note"

    Due to a limitation, `CLOB` and `NTEXT` fields cannot be sorted or compared in a query. For example, trying to add a `CLOB` field as a crosstab column with domain query optimization enabled will result in an error message.

## <a id="Enabling_Proprietary_Types"></a>Enabling Proprietary Types

JasperReports Server provides a JDBC-to-Java type mapping for all standard JDBC column types for use in Domains. However, some databases have proprietary types that you may need to map to a Java type with a special configuration. Some proprietary types, such as NVARCHAR2 for Oracle, are already mapped by default.

As a prerequisite, the proprietary type must be logically equivalent to one of following Java classes:

|   |   |   |
| --- | --- | --- |
| <code>java.lang.Boolean</code><br><code>java.lang.Byte</code><br><code>java.lang.Character</code><br><code>java.lang.Double</code><br><code>java.lang.Float</code> | <code>java.lang.Integer</code><br><code>java.lang.Long</code><br><code>java.lang.Short</code><br><code>java.lang.String</code><br><code>java.math.BigDecimal</code> | <code>java.sql.Date</code><br><code>java.sql.Time</code><br><code>java.sql.Timestamp</code><br><code>java.util.Date</code> |

There are two ways to create a mapping for a proprietary type, as shown in the following table:

- Modify the generic mapping for `NUMERIC` types. By default, any numeric type that doesn't match one of the other types is mapped to `BigDecimal`.
- Create a secondary mapping under the special `OTHER` key, where the secondary key can be your custom type name.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Proprietary Database Type Mapping</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Properties</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`jdbc2JavaTypeMapping`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">If your proprietary type is not already defined in this file, you can add it:<br>- To modify the generic mapping, edit this line:<br><code>&lt;entry key="NUMERIC" value="java.math.BigDecimal"/&gt;</code><br>- To add a secondary key to the `OTHER` key, follow this example:<br><code>&lt;entry key="OTHER"&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;map&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;entry key="NVARCHAR2" value="java.lang.String"/&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;/map&gt;<br>&lt;/entry&gt;</code></td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">To modify the generic mapping, edit this line:</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">To add a secondary key to the `OTHER` key, follow this example:</td>
</tr>
</table>

## <a id="Extending_JDBC_Type_Mapping"></a>Extending JDBC Type Mapping

Some database types are not even mapped to a JDBC type. In particular, Oracle uses `TIMESTAMP WITH TIME ZONE` and `TIMESTAMP WITH LOCAL TIME ZONE` that must be mapped in order to appear in JasperReports Server. If there are other types in your database, you can override or extend the JDBC type mapping with the following configuration:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Extending JDBC Type Mapping</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`codeToJdbcTypeMapping`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">This property contains a map of database type codes to JDBC types. By default the codes for Oracle `TIMESTAMP` types are mapped:<br><code>&lt;entry key="-101" value="TIMESTAMP"/&gt;<br>&lt;entry key="-102" value="TIMESTAMP"/&gt;</code><br>Add or replace these entries to map additional types from your database.</td>
</tr>
</table>

### Overriding JDBC Type Mapping for Selected Database

The `applicationContext-jdbc-metadata.xml` file contains `jdbcMetaConfiguration`. It is global for all drivers and contains the following two properties, that are used to map JDBC type to Java types:

- `jdbc2JavaTypeMapping`
- `codeToJdbcTypeMapping`

In some cases, database or JDBC driver vendors may use the same Type Code or JDBC type for different data types. To address this, JasperReports Server allows the definition of custom mappings for specific databases while keeping the global configuration intact.

For example, the native MS SQL Server driver might return code 92 for a column of type `Time(3)`. By default, JasperReports Server maps code 92 to `java.sql.Types.TIME`. However, different JDBC drivers may interpret this code differently; for instance, the Progress SQL Server driver maps it to `java.sql.Types.TIMESTAMP`. To adjust MS SQL Server behaviour, a specific configuration for the MS SQL Server driver can be added to override the default mapping.

Follow these steps to customize the configuration:

1. Find the `<bean class="com.jaspersoft.jasperserver.api.engine.common.domain.JdbcDriverMetaConfigurationImpl">` in the `../WEB-INF/applicationContext-jdbc-metadata.xml` file.
2. Uncomment the bean and set its properties:

```
<bean class="com.jaspersoft.jasperserver.api.engine.common.domain.JdbcDriverMetaConfigurationImpl">
    <property name="databaseProductName" value="Microsoft SQL Server"/>
    <property name="codeToJdbcTypeMapping">
        <map>
            <entry key="92" value="TIMESTAMP"/>
            <entry key="8" value="FLOAT_OR_DOUBLE_TYPE"/>
        </map>
    </property>
</bean>
```

Ensure that the class is set to `com.jaspersoft.jasperserver.api.engine.common.domain.JdbcDriverMetaConfigurationImpl`, indicating that this bean can override the default configuration per driver type. The `databaseProductName` value should be set to the JDBC Driver Name found in the driver's official documentation or retrieved by executing `getDatabaseProductName()` in Java code.

1. Restart JasperReports Server.

In this specific configuration for the MS SQL Server driver, the `codeToJdbcTypeMapping` property is adjusted to override the default mappings for code 92 and code 8.

In certain scenarios, MS SQL Server may return code 8 for columns of the Float type. This default code is later mapped to `java.sql.Types.DOUBLE`. However, challenges arise when the same code is used for other data types like Real or Double, and this behavior can vary between JDBC driver vendors. For example, the Progress JDBC driver interprets such columns as `java.lang.Float`.

To resolve this difference, a specialized mapping is introduced by assigning code 8 to `FLOAT_OR_DOUBLE_TYPE`. This addition adds an extra check performed later in the `jdbc2JavaTypeMapping` property:

```
<property name="jdbc2JavaTypeMapping">
    <map>
        <!-- ... other mappings ... -->
        <entry key="FLOAT_OR_DOUBLE_TYPE">
            <map>
                <entry key="float" value="java.lang.Float"/>
                <entry key="otherColumnTypes" value="java.lang.Double"/>
            </map>
        </entry>
    </map>
</property>
```

In this configuration:

- For columns identified as float, JasperReports Server maps the type to `java.lang.Float`.
- For other floating-point types like double, real, or numeric, identified by the value `otherColumnTypes`, the mapping is set to `java.lang.Double`.

## <a id="Accessing_Materialized_Views"></a>Accessing Materialized Views

Domains access tables and views by default, but some databases support other structures such as materialized views. These alternate table structures don't show up by default, but you can often configure Domains to display and access them.

If the JDBC driver for your database assigns a standard table type identifier to the materialized view, you can access it in Domains, Ad Hoc views, and reports. To find the table type, use a JDBC client such as the [SQuirreL tool](http://squirrel-sql.sourceforge.net/) to view your database schema. In SQuirreL, use the **Objects** tab to browse the tables and views organized by table type. Look for your materialized view and note its table type.

The table type values are defined in the [DatabaseMetaData.html.getTables()](http://docs.oracle.com/javase/7/docs/api/java/sql/DatabaseMetaData.html#getTables(java.lang.String,%20java.lang.String,%20java.lang.String,%20java.lang.String[])) documentation. When you know the string corresponding to your table type, add it to the following configuration value:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Accessing Materialized Views</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-jdbc-metadata.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`tableTypes`</td>
<td markdown="span">`jdbcMetaConfiguration`</td>
<td markdown="span">Uncomment the JDBC table type corresponding to the materialized view or other table structure in your databases, for example:<br>`<value>LOCAL TEMPORARY</value>`</td>
</tr>
</table>

## <a id="Modifying_Domain_Calculated_Field_Variable_Behavior"></a>Modifying Domain Calculated Field Variable Behavior

The property `resolveDomainCalcFieldVariableInAdvance` included in `WEB-INF/applicationContext-adhoc-dataStrategy.xml` for `bean id="commonDomainDataStrategy"` allows you to calculate a domain calculated field in two ways. The default value is set to `false`, and the behavior overrides the `lookupExpression(Variable var)` in `ColumnCalculation`.

For example, if you have a domain calculated field expression such as “coverage / allowance”, it will translate to sum(coverage) / sum(allowance) instead of sum(coverage / allowance).

You can change the default domain calculated field variable behavior to use a sum aggregation (the original behavior prior to JasperReports Server 7.8) with the following configuration:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Modifying Domain Calculated Field Variable Behavior</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-adhoc-dataStrategy.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`resolveDomainCalcFieldVariableInAdvance`</td>
<td markdown="span">`commonDomainDataStrategy`</td>
<td markdown="span">Set value to `true`:<br>`<property name="resolveDomainCalcFieldVariableInAdvance" value="true"/>`</td>
</tr>
</table>
