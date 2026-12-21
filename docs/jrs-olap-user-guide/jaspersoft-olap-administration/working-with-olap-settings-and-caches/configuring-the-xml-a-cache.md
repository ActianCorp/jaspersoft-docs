# Configuring the XML/A Cache

When JasperReports Server connects to an XML/A provider to retrieve data that populate views and reports, it relies on a cache to improve performance. When data is first requested from the XML/A provider, it is retrieved and cached. Subsequent requests for the data are then fulfilled from the cache until it is refreshed. You can configure the frequency and behavior of the cache’s refresh mechanism by editing a properties file, as shown in the following table.

| XML/A Cache Configuration |   |   |
|---|---|---|
| Configuration File |   |   |
| …\\WEB-INF\\applicationContext-olap-connection.xml |   |   |
| Property | Value | Description |
| <code>OLAP4J&#95;CACHE</code> | <code>org.olap4j.driver.xmla.cache.XmlaOlap4jNamedMemoryCache</code> <br> <br> | Do not change this value. |
| <code>OLAP4J&#95;CACHE&#95;NAME</code> | <code>org.olap4j.driver.xmla.cache.XmlaOlap4jNamedMemoryCache</code> <br> <br> | Do not change this value. |
| <code>OLAP4J&#95;CACHE&#95;MODE</code> | <code>LFU</code> | Specifies the eviction policy to use when determining what data to evict from the cache. Valid values are:<br>- `LIFO`: Last In First Out<br>- `FIFO`: First In First Out<br>- `LFU`: Least Frequently Used<br>- `MFU`: Most Frequently Used |
|   | **•** | <code>LIFO</code>: Last In First Out |
|   | **•** | <code>FIFO</code>: First In First Out |
|   | **•** | <code>LFU</code>: Least Frequently Used |
|   | **•** | <code>MFU</code>: Most Frequently Used |
| <code>OLAP4J&#95;CACHE&#95;SIZE</code> | Commercial Editions: <code>10000</code><br>Community Project: <code>1000</code> | The number of cache entries to maintain. The number of entries generated is determined by the number of queries sent to the XML/A provider via SOAP. |
| <code>OLAP4J&#95;CACHE&#95;TIMEOUT</code> | Commercial Editions: <code>3600</code><br>Community Project: <code>600</code> | The length of time, expressed in seconds, to keep an entry in the cache. The default is one hour in commercial editions and ten minutes in the community project. |
