# Installing the WAR File Using js-install Scripts

Follow this procedure to install JasperReports Server using the WAR file distribution. The js-install shell scripts, supported on Windows, Linux, and Mac, do most of the work for you.

**Prerequisites for installing the WAR file**

1. Install a supported version of the Java Development Kit (JDK). See the *TIBCO Jaspersoft Supported Platforms Datasheet* document on the [Documentation section](http://community.jaspersoft.com/documentation) of the Jaspersoft Community website for a list.
2. Create and set the `JAVA_HOME` system environment variable to point to the Java JDK location.
3. Locate or install one of the following application servers. See the *Jaspersoft Platform Support Guide* for supported versions:
    - Apache Tomcat
    - JBoss EAP or Wildfly (additional steps may be required for JBoss EAP or Wildfly. Please see [Additional Steps for Using JBoss EAP, JBoss Web Server or Wildfly](additional-steps-for-using-db2-and-js-in.md)).
4. Locate or install the PostgreSQL, MySQL, Oracle, SQL Server, or DB2 database. If you use DB2, follow the steps in [Additional Steps for Using DB2 and js-install Scripts](additional-steps-for-using-db2-and-js-in.md).

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    The target database can be on a remote server. The application server should reside on the local machine. |
|---|---|

For an optional pre-install validation test, run `js-install.bat/sh test`. See [js-install Script Test Mode](troubleshooting-your-server-configuratio.md) for more information.

**To install the WAR file using js-install scripts**

The scripts are intended for the bash shell.

| ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    If installing to non-Linux Unix platforms such as IBM AIX, FreeBSD, or Solaris, the bash shell is required for using the js-install scripts. |
|---|---|

1. Extract all files from `js-jrs_9.0.0_bin.zip`. Choose a destination, such as:
    - On Windows: `C:\Jaspersoft`
    - On Linux: `/home/<user>`
    - On Mac: `/Users/<user>`

        The directory, `on Linux_bin`, appears in the file location you choose.
2. Copy the `<dbType>_master.properties` file for your database from `sample_conf` and paste it to `buildomatic`:
    - Copy from: `<js-install>/buildomatic/sample_conf/`
    - Paste to: `<js-install>/buildomatic`

        For example, if your database is PostgreSQL, copy `postgresql_master.properties` to `<js-install>/buildomatic`.
3. Rename the file that you copied to `default_master.properties`.
4. Edit the `default_master.properties` file to add the settings for your database and application server. Sample Values for the default_master.properties File lists sample property values for each supported database.

**Sample Values for the default_master.properties File**

| Database | Sample Property Values |
|---|---|
| PostgreSQL | <code>appServerType=tomcat &#91;jboss-eap-7, wildfly, skipAppServerCheck&#93; appServerDir=c:&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 9.0 dbHost=localhost dbUsername=postgres dbPassword=postgres</code> |
| MySQL | <code>appServerType=tomcat &#91;jboss-eap-7, wildfly, skipAppServerCheck&#93; appServerDir=c:&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 9.0 dbUsername=root dbPassword=password dbHost=localhost</code> |
| Standard Oracle options | <code>appServerType=tomcat &#91;jboss-eap-7, wildfly, skipAppServerCheck&#93; appServerDir=c:&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 9.0 dbUsername=jasperserver dbPassword=password sysUsername=system sysPassword=password dbHost=hostname</code> |
| Additional options for Oracle CDB with common users | If you are using Oracle CDB and you want to use a common Jaspersoft user, then use the settings for Oracle with the following changes:<br><code>dbUsername=c##jasperserver</code><br><code>sid=orclcdb</code><br>If you are using sample databases:<br><code>foodmart.dbUsername=c##foodmart</code><br><code>sugarcrm.dbUsername=c##sugarcrm</code> |
| DB2 | <code>appServerType=tomcat &#91;jboss-eap-7, wildfly, skipAppServerCheck&#93; appServerDir=c:&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 9.0 dbUsername=db2inst1 dbPassword=password dbHost=localhost</code><br>If you use DB2, follow the steps in [Additional Steps for Using DB2 and js-install Scripts](additional-steps-for-using-db2-and-js-in.md) |
| SQL Server | <code>appServerType=tomcat &#91;jboss-eap-7, wildfly, skipAppServerCheck&#93; appServerDir=c:&#92;&#92;Program Files&#92;&#92;Apache Software Foundation&#92;&#92;Tomcat 9.0 dbUsername=sa dbPassword=sa</code><br><code>dbHost=localhost</code> |
| Additional options for all databases | (Optional) <code>jrws.deploy.webapps=true</code><br>(Optional) <code>jrws.repo.url=http://localhost:8080/repo</code><br>(Optional) <code>jrws.jrio.url=http://localhost:8080/jrio</code><br>By default, JasperReports Web Studio applications are installed into the same application server as JasperReports Server, as configured in the <code>appServerDir</code> property.<br>If you do not want to deploy the JasperReports Web Studio applications, set<br><code>jrws.deploy.webapps=false</code>.<br>In that case the integrated JasperReports Web Studio stops working.<br>From JasperReports Server, you can still view the **Open in Editor** option. This option must be disabled from the context menu.<br>For steps on how to disable the **Open in Editor** option, refer to the JasperReports Server *Administrator Guide*.<br>If you have already deployed JasperReports Web Studio on another server you can skip deploying it with JasperReports Server and just point to that remote applications by setting:<br><code>jrws.deploy.webapps=false</code><br><code>jrws.repo.url=http://&lt;jasper-reports-webstudio-host&gt;:8080/repo</code><br><code>jrws.jrio.url=http://&lt;jasper-reports-webstudio-host&gt;:8080/jrio</code> |

For the Split installation, configure the additional settings in the `default_master.properties` file as described in [Additional Buildomatic Configuration for Split Installation Upgrade](../introduction/installation-types.md).

| ![](../images/note-icon-ns-28x28-d0c488.png) | Note the following:<br>When the property <code>appServerType</code> is set to <code>skipAppServerCheck</code>, buildomatic skips any application server validation.<br>Backslashes in paths must be doubled in properties files, for example:<br>appServerDir=C:\\\\Apache Software Foundation\\\\Tomcat 9.0.<br>The <code>dbUsername</code> must be the same as the Oracle user name. In addition, buildomatic does with the “sys as sysdba” syntax.<br>For Oracle without CDB with common users, do not use the <code>c##jasperserver dbUsername</code>. Use the standard <code>jasperserver dbUsername</code> instead. |
|---|---|

| ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    On Linux, if Tomcat is installed using apt-get, yum, or rpm, see [Tomcat Installed Using apt-get/yum](../troubleshooting/application-server-related-problems.md). |
|---|---|

5. In case DB2, SQL Server or Oracle databases are used you must install the required JDBC driver. For steps to install, see [Installing Database Vendor JDBC Drivers](../jvm-options-license-setup-working-with-j/working-with-jdbc-drivers.md).
6. Run the `js-install` script:
- Start your database server.
    1. Stop your application server.
    1. Open Command Prompt as Administrator on Windows or open a terminal window on Linux and Mac OSX.
    1. Run the `js-install` script for the version and files that you want, as shown in the following table:

| Commands | Description |
|---|---|
| <code>cd &lt;js-install&gt;/buildomatic</code> |   |
| <code>js-install.bat</code> (Windows)<br><code>./js-install.sh</code> (Linux and Mac OSX) | Installs JasperReports Server and JasperReports Web Studio, sample data, and sample databases (foodmart and sugarcrm) |
| <code>js-install.bat minimal</code> (Windows)<br><code>./js-install.sh minimal</code> (Linux and Mac OSX) | Installs JasperReports Server and JasperReports Web Studio, but not the sample data and sample databases |

If you encounter errors during the `js-install` script execution, see [Error Running js-install Scripts (js-install.bat/sh)](troubleshooting-your-server-configuratio.md).

7. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](../jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).

8. Set up the license (required) as described in [Setting Up the JasperReports Server License](../jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

| ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    To view the output log, look in: `<js-install>/buildomatic/logs/js-install-<date>.log` |
|---|---|

| ![](../images/note-icon-ns-28x28-d0c488.png) | Installing JasperReports Server automatically generates encryption keys that reside on the file system. These keys are stored in a dedicated Jaspersoft keystore. Make sure that this keystore is properly secured and backed up, as described in the *JasperReports Server Security Guide*. |
|---|---|

## Installing Chrome/Chromium

You need to install and configure Chrome/Chromium to export the reports and dashboards to PDF and other output formats.

For information about configuring Chrome/Chromium in JasperReports Server, see the *JasperReports Server Administrator Guide*.
