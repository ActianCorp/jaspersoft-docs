# Manually Creating the JasperReports Server Database

If you can’t use the `js-install` scripts to create the JasperReports Server database and the sample databases, you can create them manually. Follow the instructions for your database to create the repository database and optional sample databases:

- PostgreSQL
- MySQL
- Oracle
- DB2
- SQL Server

The commands in these sections have been tested at Jaspersoft, but the commands you need to use on your database instance may be different.

| ![](images/note-icon-ns-e85f88.png) | For running the Ant commands, you need to edit the <code>default&#95;master.properties</code> file to add the settings for your database and application server as described in [Installing the WAR File Using js-install Scripts](installing-the-war-file-for-production/installing-the-war-file-using-js-install.md). |
|---|---|

## PostgreSQL

**To manually create the JasperReports Server database in PostgreSQL**

1. On the Windows, Linux, or Mac command line, enter these commands:

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/postgresql psql -U postgres -W postgres=#create database jasperserver encoding=’utf8’; postgres=#&#92;c jasperserver; postgres=#&#92;i js-pro-create.ddl postgres=#&#92;i quartz.ddl postgres=#&#92;q</code> |
|---|

2. Run the following commands to install the JSAudit database:

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/postgresql psql -U postgres -W postgres=#create database jsaudit; postgres=#&#92;c jsaudit; postgres=#&#92;i js-pro-create-audit.ddl postgres=#&#92;q</code> |
|---|

3. (Optional) Run the following commands if you want to install sample databases:

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/postgresql psql -U postgres -W postgres=#create database sugarcrm encoding=’utf8’; postgres=#create database foodmart encoding=’utf8’; postgres=#&#92;c sugarcrm; postgres=#&#92;i sugarcrm.sql; (first make sure the file is unzipped) postgres=#&#92;c foodmart; postgres=#&#92;i foodmart-postqresql.sql; (first make sure the file is unzipped) postgres=#&#92;i supermart-update.sql; postgres=#&#92;q</code> |
|---|

4. If you didn't install the optional sample databases, complete the installation with these commands:

    `cd <js-install>/buildomatic`

    `js‑ant import-minimal-pro`

    `js-ant deploy-webapp-pro`

If you installed the optional sample databases, complete the installation with these commands:

`cd <js-install>/buildomatic`

`js‑ant import-sample-data-pro`

`js-ant deploy-webapp-pro`

For more information about executing the Ant scripts, see [Installing the WAR File Manually](installing-the-war-file-for-production/installing-the-war-file-manually.md).

5. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
6. Set up the JasperReports Server License (required) as described in [Setting Up the JasperReports Server License](jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

## MySQL

**To manually create the JasperReports Server database in MySQL**

You can use the MySQL client software, `mysql.exe` or `mysql`, to interact with the MySQL database.

| !!! note<br>    ![](images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    For specific details on connecting to the MySQL database and setting privileges for databases and db users, please refer to the documentation provided with your database. |
|---|---|

1. On the Windows, Linux, or Mac command line, enter the following commands to create and initialize the JasperReports Server database.

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/mysql mysql -u root -p mysql&gt;create database jasperserver character set utf8; mysql&gt;use jasperserver; mysql&gt;source js-pro-create.ddl mysql&gt;source quartz.ddl mysql&gt;exit</code> |
|---|

2. Run these commands to create and initialize the JSAudit database.

| <code>mysql -u root -p mysql&gt;create database jsaudit; mysql&gt;use jsaudit; mysql&gt;source js-pro-create-audit.ddl mysql&gt;exit</code> |
|---|

3. (Optional) Run these commands to install sample databases:

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/mysql mysql -u root -p mysql&gt;create database sugarcrm; mysql&gt;create database foodmart; mysql&gt;use sugarcrm; mysql&gt;source sugarcrm.sql;(first make sure the file is unzipped) mysql&gt;use foodmart; mysql&gt;source foodmart-mysql.sql; (first make sure the file is unzipped) mysql&gt;source supermart-update.sql; mysql&gt;exit</code> |
|---|

4. If you didn't install the optional sample databases, complete the installation with these commands:

    `cd <js-install>/buildomatic`

    `js‑ant import-minimal-pro`

    `js-ant deploy-webapp-pro`

If you installed the optional sample databases, complete the installation with these commands:

`cd <js-install>/buildomatic`

`js‑ant import-sample-data-pro`

`js-ant deploy-webapp-pro`

For more information about executing the Ant scripts, see [Installing the WAR File Manually](installing-the-war-file-for-production/installing-the-war-file-manually.md).

5. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
6. Set up the JasperReports Server License (required) as described in [Setting Up the JasperReports Server License](jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

## Oracle

**To manually create the JasperReports Server database in Oracle**

You can use the Oracle client software, `sqlplus.exe` or `sqlplus`, to interact with Oracle.

| !!! note<br>    ![](images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    For specific details on connecting to the Oracle database and setting privileges for databases and db users, please refer to the documentation provided with your database. |
|---|---|

1. On the Windows, Linux, or Mac command line, enter the following commands to create and initialize the JasperReports Server database.

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/oracle sqlplus /nolog (start sqlplus client) SQL&gt; connect system/password (use your sysUsername and password) (or SQL&gt;connect sys/password as sysdba SQL&gt; create user jasperserver identified by password; (as sys user) SQL&gt; grant connect, resource to jasperserver; (as sys user) SQL&gt; grant unlimited tablespace to jasperserver; (as sys user) SQL&gt; connect jasperserver/password@ORCL (use your password, your SID) SQL&gt; @/opt/jasperreports-server-pro-8.0.0-bin/buildomatic/install&#95;resources/sql/oracle/js-pro-create.ddl SQL&gt; @/opt/jasperreports-server-pro-8.0.0-bin/buildomatic/install&#95;resources/sql/oracle/js-pro-create-audit.ddl SQL&gt; @/opt/jasperreports-server-pro-8.0.0-bin/buildomatic/install&#95;resources/sql/oracle/quartz.ddl SQL&gt; exit</code> |
|---|

2. To create and initialize the JSAudit database, enter the following commands.

| <code>SQL&gt; create user jsaudit identified by password; (as sys user) SQL&gt; grant connect, resource to jsaudit; (as sys user) SQL&gt; grant unlimited tablespace to jsaudit; (as sys user) SQL&gt; connect jsaudit/password@ORCL SQL&gt; @/opt/jasperreports-server-pro-8.0.0-bin/buildomatic/install&#95;resources/sql/oracle/js-sequence-create.ddl SQL&gt; @/opt/jasperreports-server-pro-8.0.0-bin/buildomatic/install&#95;resources/sql/oracle/js-pro-create-audit.ddl SQL&gt; exit</code> |
|---|

3. Go to the `<js-install>/buildomatic` path and configure the `default_master.properties` file with the required values. For example:

    `cd <js-install>/buildomaticdbUsername=jasperserverdbPassword=password sysUsername=jasperserver sysPassword=password dbHost=localhost dbPort=1521 sid=ORCL`

    `#audit props installType=split audit.dbHost=localhost audit.dbPort=1521 audit.sid=ORCL audit.dbUsername=jsaudit audit.dbPassword=password audit.dbName=jsaudit audit.sysUsername=system audit.sysPassword=password`

You can set sysUsername and sysPassword the same as dbUsername and dbPassword.

4. Create server setting with audit db schema name (auditDB=JSAUDIT), to do so:
    1. Go to `<js-install>/buildomatic/bin` path and edit the `db-common.xml` file.
    1. Add the following target at the end of file and before `</project>`:
        `<target name="import-profile-attributes"> <import-profile-attribute key="auditDB" attrValue="${audit.dbName}"/> </target>`
    1. Save the file.
    1. Run the following command:
        `./js-ant import-profile-attributes`

| ![](images/note-icon-ns-e85f88.png) | Server setting auditDB=JSAUDIT is needed for audit reports working properly on oracle in case of split installation. |
|---|---|

5. (Optional) Special edit to the `sugarcrm.sql` script that creates the `sugarcrm` sample database. The `sqlplus` command line tool interprets SQL statements differently than a JDBC call (that is, the way buildomatic executes SQL scripts). Because of this, the `sugarcrm.sql` file must be edited in order to execute using `sqlplus`. To make these edits do the following:
        - **•** Unzip the `sugarcrm.zip` file to get the `sugarcrm.sql` file. Open `sugarcrm.sql` for editing:
        - **•** Uncomment the `"-- set define off"` line to look like this `"set define off"` (Line 7)
        - **•** Uncomment the `"--/"` line that follows the `CREATE TRIGGER` statements (there are 12 of these toward the very end of the file on line 71,282. Just before the `CREATE INDEX` statements). Change to be just `"/"`. (This terminates the trigger procedure definition in `sqlplus`.)
        - **•** Save the file.

| !!! note<br>    ![](images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    If you build and load the sample databases using buildomatic, the NLS_LANG setting is automatically handled via a JDBC driver setting.<br>!!! note<br>    If you load the sample databases using buildomatic, you won't need to set any variables or make any script edits. |
|---|---|

6. (Optional) Set the `NLS_LANG` variable. The `sugarcrm` database has test data that requires a specific NLS_LANG setting in order to load into Oracle correctly. You will need to set this in your shell environment if you're manually loading the `sugarcrm` database.

| Windows: | <code>set NLS&#95;LANG=AMERICAN&#95;AMERICA.WE8ISO8859P1</code> |
|---|---|
| Linux: | <code>export NLS&#95;LANG=AMERICAN&#95;AMERICA.WE8ISO8859P1</code> |

7. (Optional) Run the following commands if you want to install sample databases:

| <code>cd &lt;js-install&gt;/buildomatic/install&#95;resources/sql/oracle sqlplus /nolog (start sqlplus client) SQL&gt; connect system/password (use your sysUsername and password) (or SQL&gt;connect sys/password as sysdba SQL&gt; create user sugarcrm identified by password; SQL&gt; create user foodmart identified by password; SQL&gt; grant connect, resource to sugarcrm; SQL&gt; grant connect, resource to foodmart; SQL&gt; connect sugarcrm/password@ORCL SQL&gt; @sugarcrm.sql (First, make sure file is unzipped) SQL&gt; connect foodmart/password@ORCL SQL&gt; @foodmart-oracle.sql (First, make sure file is unzipped) SQL&gt; @supermart-update.sql SQL&gt; exit</code> |
|---|

8. If you didn't install the optional sample databases, complete the installation with these commands:

    `cd <js-install>/buildomatic`

    `js‑ant import-minimal-pro`

    `js-ant deploy-webapp-pro`

If you installed the optional sample databases, complete the installation with these commands:

`cd <js-install>/buildomatic`

`js‑ant import-sample-data-pro`

`js-ant deploy-webapp-pro`

For more information about executing the Ant scripts, see [Installing the WAR File Manually](installing-the-war-file-for-production/installing-the-war-file-manually.md).

9. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
10. Set up the JasperReports Server License (required) as described in [Setting Up the JasperReports Server License](jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

## DB2

**To manually create the JasperReports Server database in DB2**

Use the DB2 client software, `db2` or `db2cmd`, to interact with DB2.

| !!! note<br>    ![](images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    For specific details on connecting to the DB2 database and setting privileges for databases and db users, please refer to the documentation provided with your database. |
|---|---|

1. Change to the following directory:

    `cd <js-install>/buildomatic/install_resources/sql/db2`
2. Enter these commands in the DB2 command window to create and initialize the repository database called `jsprsrvr` in DB2 to conform to the 8-character limitation:

| <code>db2 create database jsprsrvr using codeset utf-8 territory us pagesize 16384 db2 connect to jsprsrvr db2 -tf js-pro-create.ddl db2 -tf quartz.ddl</code> |
|---|

3. To create and initialize the JSAudit database, enter the following commands in the DB2 command window:

| <code>db2 create database jsaudit db2 connect to jsaudit db2 -tf js-pro-create-audit.ddl db2 exit</code> |
|---|

4. (Optional) Run the following commands in the DB2 command window if you want to install sample databases:

| <code>db2 create database sugarcrm db2 connect to sugarcrm db2 -tf sugarcrm.sql (first make sure file is unzipped) db2 create database foodmart db2 connect to foodmart db2 -tf foodmart-db2.sql (first make sure file is unzipped) db2 -tf supermart-update.sql (if script is available)</code> |
|---|

5. If you didn't install the optional sample databases, complete the installation with these commands:

    `cd <js-install>/buildomatic`

    `js‑ant import-minimal-pro`

    `js-ant deploy-webapp-pro`

If you installed the optional sample databases, complete the installation with these commands:

`cd <js-install>/buildomatic`

`js‑ant import-sample-data-pro`

`js-ant deploy-webapp-pro`

For more information about executing the Ant scripts, see [Installing the WAR File Manually](installing-the-war-file-for-production/installing-the-war-file-manually.md).

6. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
7. Set up the JasperReports Server License (required) as described in [Setting Up the JasperReports Server License](jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).

Further considerations:

- If JasperReports Server is deployed on the same host as DB2, delete the following file to avoid conflicts:

    `<db2>/SQLLIB/java/db2jcc.jar`

## SQL Server

Use the `sqlcmd` utility to manually build the `jasperserver` database.

| !!! note<br>    ![](images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    For specific details on connecting to the SQL Server database and setting privileges for databases and db users, please refer to the documentation provided with your database. |
|---|---|

**To manually create the JasperReports Server database in SQL Server**

1. Open a Command Prompt and enter the following commands using the administrator (sa) user name and password.

| <code>cd &lt;js-install&gt;&#92;buildomatic&#92;install&#95;resources&#92;sql&#92;sqlserversqlcmd -S ServerName -Usa -Psa 1&gt; CREATE DATABASE &#91;jasperserver&#93; 2&gt; GO 1&gt; USE &#91;jasperserver&#93; 2&gt; GO 1&gt; :r js-pro-create.ddl 2&gt; GO 1&gt; :r quartz.ddl 2&gt; GO</code> |
|---|

2. From the Windows Start menu, select **Microsoft SQL Server &gt;** **SQL Server Management Studio**.
3. Connect to SQL Server as the administrative database user, and check that the `jasperserver` database appears in the Object Explorer.
4. Expand Tables in the `jasperserver` database, and check that the tables have been added.

**To create and initialize the JSAudit database**

5. Run the following commands:

| <code>cd &lt;js-install&gt;&#92;buildomatic&#92;install&#95;resources&#92;sql&#92;sqlserver sqlcmd -S ServerName -Usa -Psa 1&gt; CREATE DATABASE &#91;jsaudit&#93; 2&gt; GO 1&gt; USE &#91;jsaudit&#93; 2&gt; GO 1&gt; :r js-pro-create-audit.ddl 2&gt; GO</code> |
|---|

**To manually create the optional sample databases in SQL Server**

6. Extract the files in the `sugarcrm.zip` file to the level above your current directory, placing the `sugarcrm.sql` file in this directory:

    `<js-install>\jasperserver\buildomatic\install_resources\sql\sqlserver`
7. Enter these commands to create and initialize the `sugarcrm` database:

| <code>1&gt; CREATE DATABASE &#91;sugarcrm&#93; 2&gt; GO 1&gt; USE &#91;sugarcrm&#93; 2&gt; GO 1&gt; :r sugarcrm.sql 2&gt; GO</code> |
|---|

8. You cannot initialize the foodmart database manually. Instead, change to the buildomatic directory and use the following buildomatic commands to create and initialize it from the command line:

    `js-ant create-foodmart-db`

    `js-ant load-foodmart-db`

    Alternatively, you can replace the first command and create the database manually using the following SQL Server commands, but you still have to use the buildomatic command `js-ant load-foodmart-db` to load the data:

| <code>1&gt; CREATE DATABASE &#91;foodmart&#93; 2&gt; GO 1&gt; USE &#91;foodmart&#93; 2&gt; GO</code> |
|---|

**To complete the manual installation of databases in SQL Server**

9. If you didn't install the optional sample databases, complete the installation with these commands:

    `cd <js-install>/buildomatic`

    `js‑ant import-minimal-pro`

    `js-ant deploy-webapp-pro`

If you installed the optional sample databases, complete the installation with these commands:

`cd <js-install>/buildomatic`

`js‑ant import-sample-data-pro`

`js-ant deploy-webapp-pro`

For more information about executing the Ant scripts, see [Installing the WAR File Manually](installing-the-war-file-for-production/installing-the-war-file-manually.md).

10. Set Java JVM Options (required), as described in [Setting JVM Options for Application Servers](jvm-options-license-setup-working-with-j/setting-jvm-options-for-application-serv.md).
11. Set up the JasperReports Server License (required) as described in [Setting Up the JasperReports Server License](jvm-options-license-setup-working-with-j/setting-up-the-jasperreports-server-lice.md).
