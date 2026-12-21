---
title: "The caches Service"
---

# The caches Service

The `rest_v2/caches` service allows you to clear the caches used by virtual data sources. Virtual data sources use the Teiid engine that lets you combine data from several data sources such as JDBC, JNDI, and several flavors of big data. To join the data, the Teiid engine uses an internal cache to store data. You can use this service to clear this cache, for example after updating your data sources.

For now, this service provides only cache deletion for virtual data sources.

<table markdown="1">
<tr>
<th markdown="span">Method</th>
<th colspan="3" markdown="span">URL</th>
</tr>
<tr>
<td markdown="span">DELETE</td>
<td colspan="3" markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/caches/vds/`</td>
</tr>
<tr>
<th colspan="3" markdown="span">Return Value on Success</th>
<th markdown="span">Typical Return Values on Failure</th>
</tr>
<tr>
<td colspan="3" markdown="span">204 No Content - There is nothing to return.</td>
<td markdown="span">404 Not Found - When the specified cache does not exist.</td>
</tr>
</table>
