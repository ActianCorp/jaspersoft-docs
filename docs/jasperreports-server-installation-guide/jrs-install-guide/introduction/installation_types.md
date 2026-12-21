---
title: "Installation Types"
---

# <a id="top"></a>Installation Types

As of version 8.0, JasperReports Server supports the following installations:

- Compact installation: The Repository, Audit, Access, and Monitoring tables are created in a single repository database. This is the same configuration as previous versions.
- Split installation: Only the Repository tables are created in the repository database. The Audit, Access, and Monitoring tables are created in a separate audit database. For servers with high loads or performance needs, this speeds up repository access by storing diagnostic logs separately.

The default installation is the Compact installation.

!!! note "Note"

    The Access and Audit events are now processed asynchronously using a thread pool. The default number of threads is 15 and is configurable in the applicationContext-events-logging.xml file. If you want to switch back to the synchronous mode, comment out the following section:

    ```
    <bean id="loggingEventsService" class="com.jaspersoft.jasperserver.api.logging.service.impl.LoggingFacade">  <property name="asyncExecutor" ref="asyncEventsExecutor"/></bean>
    ```

!!! note "Note"

    The binary installer does not support split installation. For split installation, use the standalone WAR file distribution, which is the official JasperReports Server installer.

## Additional Buildomatic Configuration for Split Installation Upgrade

The `default_master.properties` file handles the configuration for the Split installation upgrade.

To configure the `default_master.properties` file for the Split installation upgrade:

- Edit the `default_master.properties` file to configure settings specific to your database and application server.  
    Look for the line **Uncomment below settings ONLY for split installation** and uncomment the settings listed in the following [table](#Sample_Values_for_the_default_master.properties_File).

For example: To uncomment `# installType=split`, change it to `installType=split`.

The following [table](#Sample_Values_for_the_default_master.properties_File) lists the settings you need to uncomment with sample values for each supported database.

**<a id="Sample_Values_for_the_default_master.properties_File"></a>Sample Values for the default_master.properties File for Split Installation**

| Database | Sample Property Values |
| --- | --- |
| PostgreSQL | `# installType=split`<br>`# audit.dbHost=localhost`<br>`# audit.dbUsername=postgres`<br>`# audit.dbPassword=postgres`<br>`# audit.dbPort=5432`<br>`# audit.dbName=jsaudit` |
| MySQL | `# installType=split`<br>`# audit.dbHost=localhost`<br>`# audit.dbUsername=root`<br>`# audit.dbPassword=password`<br>`# audit.dbPort=3306`<br>`# audit.dbName=jsaudit` |
| Oracle | `# installType=split`<br>`# audit.dbHost=localhost`<br>`# audit.dbUsername=jsaudit`<br>`# audit.dbPassword=password`<br>`# audit.dbPort=1521`<br>`# audit.dbName=jsaudit`<br>`# audit.sysUsername=system`<br>`# audit.sysPassword=password`<br>`# audit.sid=ORCL`<br>If you are using an Oracle service name instead of an SID:<br>`# audit.serviceName=`: uncomment and add your service name.<br>If you are using the TIOracle JDBC driver and need to use the SYS login role as `SYSDBA`, you must configure the connection property as:<br>`# audit.AdditionalAdminProperties=;SysLoginRole=SYSDBA;User=sys;Password=password` |
| DB2 | `# installType=split`<br>`# audit.dbHost=localhost`<br>`# audit.dbUsername=db2admin`<br>`# audit.dbPassword=password`<br>`# audit.dbPort=50000`<br>`# audit.dbName=JSAUDIT`<br>For DB2, the `audit.dbName` value must be in uppercase. |
| SQL Server | `# installType=split`<br>`# audit.dbHost=localhost`<br>`# audit.dbUsername=sa`<br>`# audit.dbPassword=sa`<br>`# audit.dbPort=1433`<br>`# audit.dbName=jsaudit` |

!!! note "Note"

    Note the following:

    If the `installType=split` property is not configured, the  installation  upgrade will be compact.

    The `audit.dbPort` property is specific to the database. You can change the values for other properties as required.

Each `sample_conf/<dbType>_master.properties` file contains the properties and appropriate sample values.
