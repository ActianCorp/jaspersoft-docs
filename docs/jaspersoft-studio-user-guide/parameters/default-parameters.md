# Default Parameters

JasperReports provides some built-in parameters (internal to the reporting engine). You can read the built-in parameters, but you cannot modify or delete them. Some important built-in parameters are:

- `REPORT_CONNECTION` - For a report using JDBC, this parameter holds the JDBC connection used to run the SQL query.
- `REPORT_DATA_SOURCE` - This parameter contains the data source used to fill the report (if available).
- `REPORT_LOCALE` - This parameter contains the locale used to fill the report.

Some built-in parameters are specific to a query language. For example, if you are using the Hibernate query language, the reports automatically include the `HIBERNATE_SESSION` parameter that holds the Hibernate session for the HQL query.

The built-in parameters are:

**JasperReports Default Parameters**

| Parameter | Description |
|---|---|
| <code>REPORT&#95;CONTEXT</code> |   |
| <code>REPORT&#95;PARAMETERS&#95;MAP</code> | This is the <code>java.util.Map</code> passed to the <code>fillReport</code> method. It contains the parameter values defined by the user. |
| <code>JASPER&#95;REPORT</code> | This parameter gives access to the current <code>JasperReport</code> template object that is being filled. |
| <code>REPORT&#95;CONNECTION</code> | This is the JDBC connection passed to the report when the report is created through an SQL query. |
| <code>REPORT&#95;MAX&#95;COUNT</code> | This limits the number of records filling a report. If no value is provided, no limit is set. |
| <code>REPORT&#95;DATA&#95;SOURCE</code> | This is the data source used by the report when it is not using a JDBC connection. |
| <code>REPORT&#95;SCRIPTLET</code> | This represents the scriptlet instance used during report creation. If no scriptlet is specified, this parameter uses an instance of <code>net.sf.jasperreports.engine.JRDefaultScriptlet</code>. |
| <code>REPORT&#95;LOCALE</code> | This specifies the locale used to fill the report. If no locale is provided, the system default is used. |
| <code>REPORT&#95;RESOURCE&#95;BUNDLE</code> | This is the resource bundle loaded for this report. |
| <code>REPORT&#95;TIME&#95;ZONE</code> | This is used to set the time zone used to fill the report. If no value is provided, the system default is used. |
| <code>REPORT&#95;FORMAT&#95;FACTORY</code> | This is an instance of a <code>net.sf.jasperreports.engine.util.FormatFactory</code>. The user can replace the default one and specify a custom version using a parameter. Another way to use a particular format factory is by setting the report property <code>format factory class</code>. |
| <code>REPORT&#95;CLASS&#95;LOADER</code> | This parameter can be used to set the class loader to use when filling the report. |
| <code>REPORT&#95;URL&#95;HANDLER&#95;FACTORY</code> | Class used to create URL handlers. If specified, it replaces the default. |
| <code>REPORT&#95;FILE&#95;RESOLVER</code> | This is an instance of <code>net.sf.jasperreports.engine.util.FileResolver</code> used to resolve resource locations that can be passed to the report to replace the default implementation. |
| <code>REPORT&#95;TEMPLATES</code> | This is an optional collection of styles (<code>JRTemplate</code>) that can be used in addition to those defined in the report. |
| <code>SORT&#95;FIELDS</code> | This is an in-memory field-based data source sorting. The sorting is activated by the presence of one or more <code>&lt;sortField&gt;</code> elements in the report template. |
| <code>FILTER</code> | A <code>DatasetFilter</code> is used in addition to <code>JRDataset.getFilterExpression()</code> for filtering dataset rows. |
| <code>REPORT&#95;VIRTUALIZER</code> | This defines the class for the report filler that implements the <code>JRVirtualizer</code> interface for filling the report. |
| <code>IS&#95;IGNORE&#95;PAGINATION</code> | You can switch the pagination system on and off with this parameter (it must be a Boolean object). By default, pagination is used except when exporting to HTML and Excel formats. |
