# Configuring the Online Help

JasperReports Server professional edition includes an online help system that describes the web interface. If your users don't have Internet connectivity, or if you don't want to provide access to this system, you can configure the server to hide the help links completely.

| Online Help Configuration Options |   |   |
|---|---|---|
| Configuration File |   |   |
| .../WEB-INF/applicationContext-webHelp.xml |   |   |
| Property | Bean | Description |
| <code>showHelp</code> | <code>webHelp</code> | Determines whether the help links are displayed in the JasperReports Server web UI. Valid values are <code>true</code> and <code>false</code>.<br>The **Help** link appears at the top right corner of the web UI's pages. |
| <code>hostURL</code> | <code>webHelp</code> | Indicates the name of the computer hosting the web server where the help is running. The value depends on the version of JasperReports Server. Do not change this value. |
| <code>pagePrefix</code> | <code>webHelp</code> | Defines the default page name to pass to the web server hosting the help system. The only valid value is <code>Default&#95;CSH.htm</code> for this property. |
| <code>helpContextMap</code> | <code>webHelp</code> | Maps contexts in the application to topic identifiers in the help system. Many pages in the web application are configured for context-sensitivity. When a user clicks **Help** on such a page, JasperReports Server loads a specific topic in the help system. The topic that appears is determined by a map in the applicationContext-webHelp.xml file. The only valid values are the defaults. |
