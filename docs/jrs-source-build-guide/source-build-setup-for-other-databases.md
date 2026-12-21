# Source Build Setup for Other Databases

You can use the example settings below for Oracle, SQL Server, and DB2.

## Get Your JDBC Driver

You can choose to use the provided JDBC driver or download a native JDBC Driver.

## Download a JDBC Driver

You can download a JDBC driver appropriate for your database. In this case, additional configurations are required. You can download a JDBC driver from one of these vendor sites:

- [http://www.oracle.com/technetwork/indexes/downloads](http://www.oracle.com/technetwork/indexes/downloads) (Oracle)
- [https://www.microsoft.com/en-us/download/details.aspx?id=56615](https://www.microsoft.com/en-us/download/details.aspx?id=56615) (SQL Server)
- [http://www-01.ibm.com/software/data/db2/linux-unix-windows/downloads.html](http://www-01.ibm.com/software/data/db2/linux-unix-windows/downloads.html) (DB2)

Copy the downloaded JDBC jar to the following location:

- `<js-src>/buildomatic/conf_source/db/<dbType>/jdbc`

For example, for SQL Server the driver would go here:

- `<js-src>/buildomatic/conf_source/db/sqlserver/jdbc`

## Set Up Your Database

### Oracle

1. Go to the buildomatic directory in the source distribution:

    `cd <js-src>/jasperserver/buildomatic`
2. Copy the Oracle specific file to the current directory and change its name to `default_master.properties`:

    | Windows: | <code>copy sample&#95;conf&#92;oracle&#95;master.properties default&#95;master.properties</code> |
    |---|---|
    | Linux: | <code>cp sample&#95;conf/oracle&#95;master.properties default&#95;master.properties</code> |
3. Open the new `default_master.properties` file for editing.
4. Set the following properties for your local environment:

    | Property | Examples |
    |---|---|
    | <code>appServerType</code> | appServerType=tomcat \[jboss-eap-7, wildfly, skipAppServerCheck\] |
    | <code>appServerDir</code> | appServerDir = C:\\\\Program Files\\\\Apache Software Foundation\\\\Tomcat 9.0<br>appServerDir = /home/&lt;user&gt;/apache-tomcat-9.0 |
    | <code>sysUsername</code> | sysUsername=system |
    | <code>sysPassword</code> | sysPassword=password |
    | <code>dbUsername</code> | dbUsername=jasperserver |
    | <code>dbPassword</code> | dbPassword=password |
    | <code>dbHost</code> | <code>dbHost=localhost</code> |
    | <code>maven</code> | maven = C:\\\\apache-maven-3.9\\\\bin\\\\mvn.cmd<br>maven = /home/&lt;user&gt;/apache-maven-3.9/bin/mvn |
    | <code>js-path</code> | js-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver<br>js-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver |
    | <code>js-pro-path</code> | js-pro-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver-pro<br>js-pro-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-pro |
    | <code>repo-path</code> | repo-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver-repo<br>repo-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-repo |
    | <code>chrome.path</code> | chrome.path = C:/Program Files (x86)/Google/Chrome/Application/chrome.exe<br>chrome.path = /usr/bin/google-chrome |
5. Save the default_master.properties file.

### SQL Server

1. Go to the buildomatic directory in the source distribution:

    `cd <js-src>/jasperserver/buildomatic`
2. Copy the SQL Server specific file to the current directory and change its name to `default_master.properties`:

    | Windows: | <code>copy sample&#95;conf&#92;sqlserver&#95;master.properties default&#95;master.properties</code> |
    |---|---|
    | Linux: | <code>cp sample&#95;conf/sqlserver&#95;master.properties default&#95;master.properties</code> |
3. Edit the new `default_master.properties` file and set the following properties for your local environment:

    | Property | Examples |
    |---|---|
    | <code>appServerType</code> | appServerType=tomcat \[jboss-eap-7, wildfly, skipAppServerCheck\] |
    | <code>appServerDir</code> | appServerDir = C:\\\\Program Files\\\\Apache Software Foundation\\\\Tomcat 9.0appServerDir = /home/&lt;user&gt;/apache-tomcat-9.0 |
    | <code>dbUsername</code> | <code>dbUsername=sa</code> |
    | <code>dbPassword</code> | <code>dbPassword=sa</code> |
    | <code>dbHost</code> | <code>dbHost=localhost</code> |
    | <code>js-path</code> | js-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver<br>js-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver |
    | <code>js-pro-path</code> | js-pro-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver-pro<br>js-pro-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-pro |
    | <code>repo-path</code> | repo-path = C:\\\\JasperReports-Server-9.0.0-src\\jasperserver-repo<br>repo-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-repo |
    | <code>chrome.path</code> | chrome.path = C:/Program Files (x86)/Google/Chrome/Application/chrome.exe<br>chrome.path = /usr/bin/google-chrome |

4. Save the default_master.properties file.

### **DB2**

1. Go to the buildomatic directory in the source distribution:

    `cd <js-src>/jasperserver/buildomatic`
2. Copy the DB2 specific file to the current directory and change its name to `default_master.properties`:

    | Windows: | <code>copy sample&#95;conf&#92;db2&#95;master.properties default&#95;master.properties</code> |
    |---|---|
    | Linux: | <code>cp sample&#95;conf/db2&#95;master.properties ./default&#95;master.properties</code> |
3. Edit the new `default_master.properties` file and set the following properties for your local environment:

    | Property | Examples |
    |---|---|
    | <code>appServerType</code> | appServerType=tomcat \[jboss-eap-7, wildfly, skipAppServerCheck\] |
    | <code>appServerDir</code> | appServerDir = C:\\\\Program Files\\\\Apache Software Foundation\\\\Tomcat 9.0appServerDir = /home/&lt;user&gt;/apache-tomcat-9.0 |
    | <code>dbUsername</code> | <code>dbUsername=db2admin</code> |
    | <code>dbPassword</code> | <code>dbPassword=password</code> |
    | <code>dbHost</code> | <code>dbHost=localhost</code> |
    | <code>js-path</code> | js-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver<br>js-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver |
    | <code>js-pro-path</code> | js-pro-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver-pro<br>js-pro-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-pro |
    | <code>repo-path</code> | repo-path = C:\\\\JasperReports-Server-9.0.0-src\\\\jasperserver-repo<br>repo-path = /home/&lt;user&gt;/JasperReports-Server-9.0.0-src/jasperserver-repo |
    | <code>chrome.path</code> | chrome.path = C:/Program Files (x86)/Google/Chrome/Application/chrome.exe<br>chrome.path = /usr/bin/google-chrome |
4. Add the following additional properties, setting the correct values for your installation. For example:

    ```
    db2.driverType=4
    db2.fullyMaterializeLobData=true
    db2.fullyMaterializeInputStreams=true
    db2.progressiveStreaming=2
    db2.progressiveLocators=2
    dbPort=50000
    js.dbName=JSPRSRVR
    sugarcrm.dbName=SUGARCRM
    foodmart.dbName=FOODMART
    ```
5. Save the default_master.properties file.

| ![](images/note-icon-ns-e85f88.png) | For DB2, the database must be created manually, because it is not possible to use a JDBC call to automatically create a database on DB2. |
|---|---|
