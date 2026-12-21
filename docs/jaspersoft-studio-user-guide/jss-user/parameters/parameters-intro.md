---
title: "Parameters"
---

# <a id="jss-user-parameters_221620694_1024620"></a>Parameters

Parameters are values usually passed to the report from the application that originally requested it. They can be used for configuring report features at generation time (like the value to use in an SQL query), or to supply additional data that is not provided by the data source (like a custom report title, an application-specific path for images).

Report parameters have many functions in a report. They can be used in the `where` condition of an SQL query, or to provide additional data to the report (like the value of a title or a name of the user that runs the report).

A parameter is defined by a name and a Class, which is a Java class type. For example, a parameter of type `java.sql.Connection` may be used to populate a subreport, while a simple `java.lang.Boolean` parameter may be used to show or hide a section of the report.

This chapter contains the following sections:

- [Working With Parameters](parameters_managing.md#jss-user-parameters_221620694_1024459)
- [Default Parameters](parameters-built-in.md#jss-user-parameters_221620694_1024854)
- [Using Parameters in Queries](parameters_queries.md#jss-user-parameters_221620694_1025261)
- [Parameters Prompt](parameters-prompt.md#jss-user-parameters_221620694_1024494)
- [Parameter Sets](parameters-sets.md)
