# Print View Not Displaying in Dashboards

If you cannot display the Print view for a dashboard, there might be an issue with the size of the input control values. Input control values are passed as URL parameters on this page, and the application server can limit the length of the URL that includes the parameters.

To avoid this limit and allow large numbers of input control values in dashboard print view, edit the following configuration file or the equivalent in your application server.

| Configure Apache Tomcat to Accept Large Filter Values |   |   |
|---|---|---|
| Configuration File |   |   |
| &lt;tomcat&gt;/conf/server.xml |   |   |
| Property | Description |   |
| <code>&lt;Connector port=&quot;8080&quot; protocol=&quot;HTTP/1.1&quot; connectionTimeout=&quot;20000&quot; redirectPort=&quot;8443&quot; URIEncoding=&quot;UTF-8&quot; maxPostSize=&quot;0&quot; maxHttpHeaderSize=65535 /&gt;</code> | Add the <code>maxHttpHeaderSize</code> parameter to set the number of bytes accepted in the URL by the app server; <code>&quot;65535&quot;</code> is equivalent to 64 KB. For more information, see the [Tomcat documentation](https://tomcat.apache.org/tomcat-9.0-doc/config/http.html). |   |
