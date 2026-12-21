# Working With JDBC Drivers

This section describes how to set up your installation to use a driver other than the default driver.

## Open Source JDBC Drivers

For open source JDBC drivers, buildomatic is set up to use a single default driver. If you want to use a driver other than the default driver, you can modify the buildomatic property files that determine the default JDBC driver.

The buildomatic JDBC driver property files are set up to point to a specific driver jar. This allows for multiple driver jar files in the same `buildomatic/conf_source/db/<dbType>/jdbc` folder. During the installation procedure only the default driver jar is copied to your application server.

If you want to use a newer JDBC driver version or a different JDBC driver, you can modify the buildomatic properties seen in your `default_master.properties` file.

### PostgreSQL Example

The buildomatic/conf_source/db/postgresql/jdbc folder contains the following driver file:

`postgresql-42.2.20.jar`

If, for instance, you want to change the default driver used by PostgreSQL from type jdbc4 to jdbc3, edit your default_master.properties file:

| Overlay upgrade: | <code>&lt;overlay-folder&gt;/buildomatic/default&#95;master.properties</code> |
|---|---|
| Other upgrade: | <code>&lt;js-install&gt;/buildomatic/default&#95;master.properties</code> |

Uncomment and change:

`# maven.jdbc.version=42.2.5`

To:

`maven.jdbc.version=9.2-1002.jdbc3`

When you next run a buildomatic command, such as deploy-webapp-pro, the jdbc3 driver will be copied to your application server.

### MySQL Example

The `buildomatic/conf_source/db/mysql/jdbc` folder contains this driver file:

`mariadb-java-client-2.5.3.jar`

If, for instance, you want to use a JDBC driver built and distributed by the MySQL project, such as `mysql-connector-java-5.1.43-bin.jar`, you first need to download the driver from the MySQL Connector/J download location:

`https://dev.mysql.com/downloads/connector/j/`

Next, change your buildomatic configuration properties to point to this new driver.

Edit your default_master.properties file:

| Overlay upgrade: | <code>&lt;overlay-folder&gt;/buildomatic/default&#95;master.properties</code> |
|---|---|
| Other upgrade: | <code>&lt;js-install&gt;/buildomatic/default&#95;master.properties</code> |

Uncomment and change:

`# jdbcDriverClass=com.mysql.jdbc.Driver`

`# jdbcDataSourceClass=com.mysql.jdbc.jdbc2.optional.MysqlConnectionPoolDataSource`

`# maven.jdbc.groupId=mysql`

`# maven.jdbc.artifactId=mysql-connector-java`

`# maven.jdbc.version=5.1.43-bin`

To:

`jdbcDriverClass=com.mysql.jdbc.Driver`

`jdbcDataSourceClass=com.mysql.jdbc.jdbc2.optional.MysqlConnectionPoolDataSource`

`maven.jdbc.groupId=mysql`

`maven.jdbc.artifactId=mysql-connector-java`

`maven.jdbc.version=5.1.43-bin`

## Installing Database Vendor JDBC Drivers

JasperReports Server no longer includes JDBC drivers for the following commercial databases:

- DB2
- Oracle
- SQL Server

You can download the driver supplied by the database vendor as described below. To do this, you must first obtain and install the driver you want, then copy that driver into buildomatic.

### Oracle Example

1. Copy your Oracle driver to the following directory:

| Overlay upgrade: | <code>&lt;overlay-folder&gt;/buildomatic/conf&#95;source/db/oracle/jdbc/</code> |
|---|---|
| Other upgrade: | <code>&lt;js-install&gt;/buildomatic/conf&#95;source/db/oracle/jdbc/</code> |

### SQL Server Example

1. Copy your SQL Server driver to the following directory:

| Overlay upgrade: | <code>&lt;overlay&#95;folder&gt;/buildomatic/conf&#95;source/db/sqlserver/jdbc</code> |
|---|---|
| Other upgrade: | <code>&lt;js&#95;install&gt;/buildomatic/conf&#95;source/db/sqlserver/jdbc</code> |

2. Change to the &lt;js_install&gt;/buildomatic directory and open default_master.properties in a text editor.
3. Go to the Additional Settings section in this file.
4. Go to the first setup item, Setup Standard SQL Server JDBC Driver.
5. Uncomment the required properties and enable your driver. The following example shows how to set up default_master.properties to point to a driver named mssql-jdbc-6.4.0.jre8.jar:

| <code># 1) Setup Standard SQLServer JDBC Driver # # Uncomment and modify the value to native jdbcDriverMaker=native # # Uncomment and modify the value in order to change the default # Driver will be found here: &lt;path&gt;/buildomatic/conf&#95;source/db/sqlserver/native.jdbc # maven.jdbc.groupId=sqlserver maven.jdbc.artifactId=sqljdbc maven.jdbc.version=6.4.0.jre8</code> |
|---|

6. Save the default_master.properties file.

### DB2 Example

1. Copy your DB2 driver to the following directory:

| Overlay upgrade: | <code>&lt;overlay&#95;folder&gt;/buildomatic/conf&#95;source/db/db2/jdbc</code> |
|---|---|
| Other upgrade: | <code>&lt;js&#95;install&gt;/buildomatic/conf&#95;source/db/db2/jdbc</code> |

2. Change to the &lt;js_install&gt;/buildomatic directory and open default_master.properties in a text editor.
3. Go to the Additional Settings section in this file.
4. Go to the first setup item, Setup Standard DB2 JDBC Driver.
5. Uncomment the required properties and enable your driver.

| <code># 1) Setup Standard DB2 JDBC Driver # # Uncomment and modify the value to native jdbcDriverMaker=native # # Uncomment and modify the value in order to change the default # Driver will be found here: &lt;path&gt;/buildomatic/conf&#95;source/db/db2/native.jdbc # maven.jdbc.groupId=ibm maven.jdbc.artifactId=db2jcc maven.jdbc.version=9.7</code> |
|---|

6. Add the following additional properties, setting the correct values for your installation. For example:

| <code>db2.driverType=4 db2.fullyMaterializeLobData=true db2.fullyMaterializeInputStreams=true db2.progressiveStreaming=2 db2.progressiveLocators=2 dbPort=50000 js.dbName=JSPRSRVR sugarcrm.dbName=SUGARCRM foodmart.dbName=FOODMART</code> |
|---|

7. Save the default_master.properties file.
