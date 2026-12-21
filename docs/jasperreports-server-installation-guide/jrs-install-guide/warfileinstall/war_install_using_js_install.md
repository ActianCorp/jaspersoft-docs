---
title: "Installing the WAR File Using js-install Scripts"
---

# <a id="warfiledist_4279087660_1148723"></a>Installing the WAR File Using js-install Scripts

Follow this procedure to install JasperReports Server using the WAR file distribution. The js-install shell scripts, supported on Windows, Linux, and Mac, do most of the work for you.

**Prerequisites for installing the WAR file**

1. Install a supported version of the Java Development Kit (JDK). See the *TIBCO Jaspersoft Supported Platforms Datasheet* document on the [Documentation section](http://community.jaspersoft.com/documentation) of the Jaspersoft Community website for a list.
2. Create and set the `JAVA_HOME` system environment variable to point to the Java JDK location.
3. Locate or install one of the following application servers. See the *Jaspersoft Platform Support Guide* for supported versions:
    - Apache Tomcat
    - JBoss EAP or Wildfly (additional steps may be required for JBoss EAP or Wildfly. Please see [Additional Steps for Using JBoss EAP, JBoss Web Server or Wildfly](additional_steps_for_using_db2_and_j.md#jboss7_additional_steps) ).
4. Locate or install the PostgreSQL, MySQL, Oracle, SQL Server, or DB2 database. If you use DB2, follow the steps in [Additional Steps for Using DB2 and js-install Scripts](additional_steps_for_using_db2_and_j.md#warfiledist_db2).

!!! note "Note"

    The target database can be on a remote server. The application server should reside on the local machine.

For an optional pre-install validation test, run `js-install.bat/sh test`. See [js-install Script Test Mode](war_troubleshooting_jrs.md#warfiledist_4279087660_1143159) for more information.

**To install the WAR file using js-install scripts**

The scripts are intended for the bash shell.

!!! note "Note"

    If installing to non-Linux Unix platforms such as IBM AIX, FreeBSD, or Solaris, the bash shell is required for using the js-install scripts.

1. Extract all files from `js-jrs_10.0.0_bin.zip`. Choose a destination, such as:
    - On Windows: `C:\Jaspersoft`
    - On Linux: `/home/<user>`
    - On Mac: `/Users/<user>`

The directory, `on Linux_bin`, appears in the file location you choose.

2. Copy the `<dbType>_master.properties` file for your database from `sample_conf` and paste it to `buildomatic`:
    - Copy from: `<js-install>/buildomatic/sample_conf/`
    - Paste to: `<js-install>/buildomatic`

For example, if your database is PostgreSQL, copy `postgresql_master.properties` to `<js-install>/buildomatic`.

3. Rename the file that you copied to `default_master.properties`.
4. Edit the `default_master.properties` file to add the settings for your database and application server. [Sample Values for the default_master.properties File](#warfiledist_4279087660_1140413) lists sample property values for each supported database.

**<a id="warfiledist_4279087660_1140413"></a>Sample Values for the default_master.properties File**

| Database | Sample Property Values |
| --- | --- |
| PostgreSQL | <code>&nbsp;appServerType=tomcat &#91;jboss-eap-8, wildfly, skipAppServerCheck&#93;<br>appServerDir=c&#58;&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 10.0<br>dbHost=localhost<br>dbUsername=postgres<br>dbPassword=postgres</code> |
| MySQL | <code>appServerType=tomcat &#91;jboss-eap-8, wildfly, skipAppServerCheck&#93;<br>appServerDir=c&#58;&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 10.0<br>dbUsername=root<br>dbPassword=password<br>dbHost=localhost</code> |
| <a id="oracle-non-cdb"></a>Standard Oracle options | <code>appServerType=tomcat &#91;jboss-eap-8, wildfly, skipAppServerCheck&#93;<br>appServerDir=c&#58;&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 10.0<br>dbUsername=jasperserver<br>dbPassword=password<br>sysUsername=system<br>sysPassword=password<br>dbHost=hostname</code> |
| Additional options for Oracle CDB with common users | If you are using Oracle CDB and you want to use a common Jaspersoft user, then use the settings for Oracle with the following changes:<br><code>dbUsername=c##jasperserver</code><br><code>sid=orclcdb</code><br>If you are using sample databases:<br><code>foodmart.dbUsername=c##foodmart</code><br><code>sugarcrm.dbUsername=c##sugarcrm</code> |
| DB2 | <code>&nbsp;appServerType=tomcat &#91;jboss-eap-8, wildfly, skipAppServerCheck&#93;<br>appServerDir=c&#58;&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 10.0<br>dbUsername=db2inst1<br>dbPassword=password<br>dbHost=localhost</code><br>If you use DB2, follow the steps in [Additional Steps for Using DB2 and js-install Scripts](additional_steps_for_using_db2_and_j.md#warfiledist_db2) |
| SQL Server | <code>appServerType=tomcat &#91;jboss-eap-8, wildfly, skipAppServerCheck&#93;<br>appServerDir=c&#58;&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 10.0<br>dbUsername=sa<br>dbPassword=sa</code><br><code>dbHost=localhost</code> |
| Additional options for all databases | (Optional) `jrws.deploy.webapps=true`<br>(Optional) `jrws.repo.url=http://localhost:8080/repo`<br>(Optional) `jrws.jrio.url=http://localhost:8080/jrio`<br>By default, JasperReports Web Studio applications are installed into the same application server as JasperReports Server, as configured in the `appServerDir` property.<br>If you do not want to deploy the JasperReports Web Studio applications, set<br>`jrws.deploy.webapps=false`.<br>In that case the integrated JasperReports Web Studio stops working.<br>From JasperReports Server, you can still view the **Open in Editor** option. This option must be disabled from the context menu.<br>For steps on how to disable the **Open in Editor** option, refer to the JasperReports Server *Administrator Guide*.<br>If you have already deployed JasperReports Web Studio on another server you can skip deploying it with JasperReports Server and just point to that remote applications by setting:<br>`jrws.deploy.webapps=false`<br>`jrws.repo.url=http://<jasper-reports-webstudio-host>:8080/repo`<br>`jrws.jrio.url=http://<jasper-reports-webstudio-host>:8080/jrio` |

For the Split installation, configure the additional settings in the `default_master.properties` file as described in [Installation Types](../introduction/installation_types.md#Addition).

!!! note "Note"

    When the property `appServerType` is set to `skipAppServerCheck`, buildomatic skips any application server validation.

    Backslashes in paths must be doubled in properties files, for example:  
    appServerDir=C:\\\\Apache Software Foundation\\\\Tomcat 10.0.

    The `dbUsername` must be the same as the Oracle user name. In addition, buildomatic does with the “sys as sysdba” syntax.

    For Oracle without CDB with common users, do not use the `c##jasperserver dbUsername`. Use the standard `jasperserver dbUsername` instead.

!!! note "Note"

    On Linux, if Tomcat is installed using apt-get, yum, or rpm, see [Tomcat Installed Using apt-get/yum](../troubleshooting/application_server_related_problems.md#troubleshooting_3046823171_1129756).

5. In case DB2, SQL Server or Oracle databases are used you must install the required JDBC driver. For steps to install, see [Installing Database Vendor JDBC Drivers](../additional/jdbc-driver.md#VendorJDBCDrivers).
6. Run the `js-install` script:
1. Start your database server.
1. Stop your application server.
1. Open Command Prompt as Administrator on Windows or open a terminal window on Linux and Mac OSX.
1. Run the `js-install` script for the version and files that you want, as shown in the following table:

| Commands | Description |
| --- | --- |
| `cd <js-install>/buildomatic` |   |
| `js-install.bat`(Windows)<br>`./js-install.sh`(Linux and Mac OSX) | Installs JasperReports Server and JasperReports Web Studio, sample data, and sample databases (foodmart and sugarcrm) |
| `js-install.bat minimal`(Windows)<br>`./js-install.sh minimal`(Linux and Mac OSX) | Installs JasperReports Server and JasperReports Web Studio, but not the sample data and sample databases |

If you encounter errors during the `js-install` script execution, see [Error Running js-install Scripts (js-install.bat/sh)](war_troubleshooting_jrs.md#warfiledist_4279087660_1140504).

7. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](../additional/setting_jvm_options_for_application_.md#additional_646152231_1121908).
8. Set up the license (required) as described in [Setting Up the JasperReports Server License](../additional/setting_up_the_jasperreports_server_.md#additional_646152231_1143475).

!!! note "Note"

    To view the output log, look in: `<js-install>/buildomatic/logs/js-install-<date>.log`

!!! note "Note"

    Installing JasperReports Server automatically generates encryption keys that reside on the file system. These keys are stored in a dedicated Jaspersoft keystore. Make sure that this keystore is properly secured and backed up, as described in the *JasperReports Server Security Guide*.

# Installing Chrome/Chromium

You need to install and configure Chrome/Chromium to export the reports and dashboards to PDF and other output formats.

For information about configuring Chrome/Chromium in JasperReports Server, see the *JasperReports Server Administrator Guide*.
