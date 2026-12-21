---
title: "Running Out of Database Connections"
---

# <a id="top"></a>Running Out of Database Connections

JasperReports Server manages a pool of connections for each JDBC data source. The default number of connections is 20, but if you run many reports concurrently against the same data source you may reach the connection limit and see degraded performance. In particular, using the web service APIs, REST clients can easily launch many report executions at the same time and reach the limit.

The connection pool size is limited to avoid having too much memory permanently allocated to connections. But if you need more concurrent connections on a regular basis, you can increase the limit with the following configuration:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Reducing the Size Limit for Ad Hoc Dimensions</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`<constructor-arg type="int" value="20"/>` <br></td>
<td markdown="span">`dataSourceObjectPoolFactory` <br></td>
<td markdown="span">Change the default value to match your concurrent connections. Make sure you have enough memory to handle the connections and the concurrent report executions.</td>
</tr>
</table>

If you are using JNDI data sources, you can configure the number of connections in your application server. For more information, see the sections on JNDI in [Working With Data Sources](working_with_data_sources.md).
