---
title: "Configuring the XML/A Cache"
---

# <a id="administration_3813525456_1160869"></a>Configuring the XML/A Cache

When JasperReports Server connects to an XML/A provider to retrieve data that populate views and reports, it relies on a cache to improve performance. When data is first requested from the XML/A provider, it is retrieved and cached. Subsequent requests for the data are then fulfilled from the cache until it is refreshed. You can configure the frequency and behavior of the cache’s refresh mechanism by editing a properties file, as shown in the following table.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">XML/A Cache Configuration</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`…\WEB-INF\applicationContext-olap-connection.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Value</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`OLAP4J_CACHE`</td>
<td markdown="span">`org.olap4j.driver.xmla.cache.XmlaOlap4jNamedMemoryCache` <br> <br></td>
<td markdown="span">Do not change this value.</td>
</tr>
<tr>
<td markdown="span">`OLAP4J_CACHE_NAME`</td>
<td markdown="span">`org.olap4j.driver.xmla.cache.XmlaOlap4jNamedMemoryCache` <br> <br></td>
<td markdown="span">Do not change this value.</td>
</tr>
<tr>
<td markdown="span">`OLAP4J_CACHE_MODE`</td>
<td markdown="span">`LFU`</td>
<td markdown="span">Specifies the eviction policy to use when determining what data to evict from the cache. Valid values are:<br>- `LIFO`: Last In First Out<br>- `FIFO`: First In First Out<br>- `LFU`: Least Frequently Used<br>- `MFU`: Most Frequently Used</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`LIFO`: Last In First Out</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`FIFO`: First In First Out</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`LFU`: Least Frequently Used</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`MFU`: Most Frequently Used</td>
</tr>
<tr>
<td markdown="span">`OLAP4J_CACHE_SIZE`</td>
<td markdown="span">Commercial Editions: `10000`<br>Community Project: `1000`</td>
<td markdown="span">The number of cache entries to maintain. The number of entries generated is determined by the number of queries sent to the XML/A provider via SOAP.</td>
</tr>
<tr>
<td markdown="span">`OLAP4J_CACHE_TIMEOUT`</td>
<td markdown="span">Commercial Editions: `3600`<br>Community Project: `600`</td>
<td markdown="span">The length of time, expressed in seconds, to keep an entry in the cache. The default is one hour in commercial editions and ten minutes in the community project.</td>
</tr>
</table>
