# Installation Types

As of version 8.0, JasperReports Server supports the following installations:

- Compact installation: The Repository, Audit, Access, and Monitoring tables are created in a single repository database. This is the same configuration as previous versions.
- Split installation: Only the Repository tables are created in the repository database. The Audit, Access, and Monitoring tables are created in a separate audit database. For servers with high loads or performance needs, this speeds up repository access by storing diagnostic logs separately.

The default installation is the Compact installation.

| ![](../images/note-icon-ns-e85f88.png) | The Access and Audit events are now processed asynchronously using a thread pool. The default number of threads is 15 and is configurable in the applicationContext-events-logging.xml file. If you want to switch back to the synchronous mode, comment out the following section:<br><code>&lt;bean id=&quot;loggingEventsService&quot; class=&quot;com.jaspersoft.jasperserver.api.logging.service.impl.LoggingFacade&quot;&gt; &lt;property name=&quot;asyncExecutor&quot; ref=&quot;asyncEventsExecutor&quot;/&gt;&lt;/bean&gt;</code> |
|---|---|

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    The binary installer does not support split installation. For split installation, use the stand-alone WAR file distribution, which is the official JasperReports Server installer. |
|---|---|

## Additional Buildomatic Configuration for Split Installation Upgrade

The `default_master.properties` file handles the configuration for the Split installation upgrade.

To configure the `default_master.properties` file for the Split installation upgrade:

- Edit the `default_master.properties` file to configure settings specific to your database and application server.
    Look for the line **Uncomment below settings ONLY for split installation** and uncomment the settings listed in the following table.

    For example: To uncomment `# installType=split`, change it to `installType=split`.

    The following table lists the settings you need to uncomment with sample values for each supported database.

**Sample Values for the default_master.properties File for Split Installation**

| Database | Sample Property Values |
|---|---|
| PostgreSQL | <code># installType=split</code><br><code># audit.dbHost=localhost</code><br><code># audit.dbUsername=postgres</code><br><code># audit.dbPassword=postgres</code><br><code># audit.dbPort=5432</code><br><code># audit.dbName=jsaudit</code> |
| MySQL | <code># installType=split</code><br><code># audit.dbHost=localhost</code><br><code># audit.dbUsername=root</code><br><code># audit.dbPassword=password</code><br><code># audit.dbPort=3306</code><br><code># audit.dbName=jsaudit</code> |
| Oracle | <code># installType=split</code><br><code># audit.dbHost=localhost</code><br><code># audit.dbUsername=jsaudit</code><br><code># audit.dbPassword=password</code><br><code># audit.dbPort=1521</code><br><code># audit.dbName=jsaudit</code><br><code># audit.sysUsername=system</code><br><code># audit.sysPassword=password</code><br><code># audit.sid=ORCL</code><br>If you are using an Oracle service name instead of an SID:<br><code># audit.serviceName=</code>: uncomment and add your service name.<br><code># audit.AdditionalAdminProperties=;SysLoginRole=SYSDBA;User=sys;Password=password</code> |
| DB2 | <code># installType=split</code><br><code># audit.dbHost=localhost</code><br><code># audit.dbUsername=db2admin</code><br><code># audit.dbPassword=password</code><br><code># audit.dbPort=50000</code><br><code># audit.dbName=JSAUDIT</code><br>For DB2, the <code>audit.dbName</code> value must be in uppercase. |
| SQL Server | <code># installType=split</code><br><code># audit.dbHost=localhost</code><br><code># audit.dbUsername=sa</code><br><code># audit.dbPassword=sa</code><br><code># audit.dbPort=1433</code><br><code># audit.dbName=jsaudit</code> |

| ![](../images/note-icon-ns-e85f88.png) | Note the following:<br>If the <code>installType=split</code> property is not configured, the installation  upgrade will be compact.<br>The <code>audit.dbPort</code> property is specific to the database. You can change the values for other properties as required. |
|---|---|

Each `sample_conf/<dbType>_master.properties` file contains the properties and appropriate sample values.
