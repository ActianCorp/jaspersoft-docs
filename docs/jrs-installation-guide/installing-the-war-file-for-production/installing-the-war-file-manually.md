# Installing the WAR File Manually

You may need to install the WAR file manually when you cannot use the `js-install` scripts.

The manual buildomatic steps described in this procedure execute the same Ant targets as the `js-install` script (`js-install.sh`/`.bat`). The procedure shows which buildomatic targets to run manually if you are unable to use the `js-install` scripts.

**To install the WAR file distribution using manual buildomatic steps**

1. Start your database server.
2. Stop your application server.
3. Create and edit a `default_master.properties` file to add the settings in for your database and application server as described in [Installing the WAR File Using js-install Scripts](installing-the-war-file-using-js-install.md).
4. Open a Command Prompt as Administrator on Windows or open a terminal window on Linux or Mac. Run the following commands.

**Buildomatic Targets to Execute to Install the WAR File**

| Commands | Description |
|---|---|
| <code>cd &lt;js-install&gt;/buildomatic</code> | Makes the buildomatic directory your current directory. |
| <code>js-ant create-js-db</code> | Creates the JasperReports Server repository database. |
| <code>js-ant create-sugarcrm-db</code><br><code>js-ant create-foodmart-db</code> | (Optional) Creates the sample databases. |
| <code>js-ant load-sugarcrm-db</code><br><code>js-ant load-foodmart-db</code> | (Optional) Loads sample data into the sample databases. |
| <code>js-ant update-foodmart-db</code> | (Optional) Initializes the sample databases |
| <code>js-ant init-js-db-pro</code><br><code>js-ant import-minimal-pro</code> | Initializes the <code>jasperserver</code> database, loads core application data. Running js-ant import-minimal-pro is mandatory. The server needs this data to function. |
| <code>js-ant import-sample-data-pro</code> | (Optional) Loads the demos that use the sample data. |
| <code>js-ant deploy-webapp-pro</code> | Configures and deploys the WAR file to Tomcat or JBoss. |
| <code>js-ant deploy-jrws</code> | Deploys only JasperReports Web Studio apps into the application server configured using the <code>appServerDir, jrws.repo.url and jrws.jrio.url</code> properties in the <code>default&#95;master.properties</code> file. |
| <code>js-ant create-audit-db</code> | (Optional) Creates the audit database. Required only for the Split installation. |
| <code>js-ant init-audit-db-pro</code> | (Optional) Initializes the audit database. Required only for the Split installation. |

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    On non-Linux Unix platforms, the js-ant commands may not be compatible with all shells. If you have errors, use the `bash` shell explicitly. For more information, see [Bash Shell for Solaris, IBM AIX, HP UX and FreeBSD](../troubleshooting/bash-shell-for-solaris-ibm-aix-hp-ux-and.md). |
|---|---|

If you encounter an error when running `create-sugarcrm-db`, `create-foodmart-db`, or `create-js-db`, you can create the JasperReports Server database manually using the database administration tool for your particular database type. To create the JasperReports Server database manually for PostgreSQL, MySQL, Oracle, SQL Server, or DB2, refer to [Manually Creating the JasperReports Server Database](../manually-creating-the-jasperreports-serv.md).

If you have previously installed the databases, you can drop the old versions and then recreate the databases. To do this, run the following drop commands before running the commands in Buildomatic Targets to Execute to Delete Sample Databases

**Buildomatic Targets to Execute to Delete Sample Databases**

| Commands | Description |
|---|---|
| <code>js-ant drop-sugarcrm-db</code><br><code>js-ant drop-foodmart-db</code> | (Optional) Deletes the sample databases. |
| <code>js-ant drop-js-db</code> | (WARNING) Deletes the JasperReports Server repository database. Only run this command if you intend to recreate the <code>jasperserver</code> database |
| <code>js-ant drop-audit-db</code> | (Optional) Deletes the audit database.<br>Required only for the Split installation, or if the previous installation was Split, or for the database clean up after a Split installation. |

5. Set Java JVM Options (required) as described in [Setting JVM Options for Application Servers](../jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
6. Set up the license (required) as described in [Setting Up the JasperReports Server License](../jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

| ![](../images/note-icon-ns-28x28-d0c488.png) | Installing JasperReports Server automatically generates encryption keys that reside on the file system. These keys are stored in a dedicated Jaspersoft keystore. Make sure that this keystore is properly secured and backed up, as described in the *JasperReports Server Security Guide*. |
|---|---|
