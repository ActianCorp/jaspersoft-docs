# Ad Hoc Filter With All Values Causing Error

When using filters in the Ad Hoc Editor, your browser sends lists of values to the server with a POST operation. If you filter a field with tens or hundreds of thousands of distinct values, and then select all values, your browser sends megabytes of data in the POST operation. Some application servers are configured to reject such large inputs by default.

For example, if you select 100,000 values in an Ad Hoc filter on a default installation on Tomcat, Tomcat logs an error and redirect the user to the JasperReports Server home page. The Tomcat error log may contain the following entry:

```
2013-09-30 15:12:33,847 ERROR errorPage_jsp,http-8080-6:559 - stack trace of
exception that redirected to errorPage.jsp
java.lang.NullPointerException
```

If you apply filters to fields with large numbers of distinct values, make sure that your app server is configured to accept large input. The following table shows how to configure the Apache Tomcat. For other app servers, refer to your app server's documentation about POST operations.

| Configure Apache Tomcat to Accept Large Filter Values |   |   |
|---|---|---|
| Configuration File |   |   |
| &lt;tomcat&gt;/conf/server.xml |   |   |
| Property | Description |   |
| <code>&lt;Connector port=&quot;8080&quot; protocol=&quot;HTTP/1.1&quot; connectionTimeout=&quot;20000&quot; redirectPort=&quot;8443&quot; URIEncoding=&quot;UTF-8&quot; maxPostSize=&quot;0&quot; /&gt; or maxPostSize=&quot;-1&quot; /&gt;</code> | Add the <code>maxPostSize</code> parameter to set the number of bytes accepted by the app server.<br>For Tomcat 8 and 9, "-1" indicates that there is no limit ([Tomcat 9 documentation](http://tomcat.apache.org/tomcat-9.0-doc/config/ajp.html)). |   |
