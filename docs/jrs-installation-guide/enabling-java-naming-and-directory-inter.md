# Enabling Java Naming and Directory Interface (JNDI) Security

Enabling JNDI security or restricted access provides access-control to data sources. With JNDI restricted access, read-only access is provided to data sources.

This chapter includes the following sections:

- Additional Buildomatic Configuration for JNDI Security Installation Upgrade
- Create Read-only Users
- Websphere Installation for Enabling JNDI Security
- Weblogic Installation for JNDI Security
- Enabling JNDI Security post Installing JasperReports Server

## Additional Buildomatic Configuration for JNDI Security  Installation Upgrade

The `default_master.properties` file handles the configuration for the JNDI security  installation upgrade.

To configure the `default_master.properties` file for the JNDI security  installation upgrade:

- Edit the `default_master.properties` file to configure settings specific to your database and application server.

    Look for the line **Disable Edit/Delete access to jasperserver and jasperserverAudit JNDI connections** and uncomment the settings listed in Sample Values for the default_master.properties File for JNDI Restricted Access Installation.

    For example: To uncomment  `#jndi.restrictedAccess=true`, change it to `jndi.restrictedAccess=true`.

    Sample Values for the default_master.properties File for JNDI Restricted Access Installation lists the settings that you need to uncomment with sample values for each supported database.

**Sample Values for the default_master.properties File for JNDI Restricted Access Installation**

| Database | Sample Property Values |
|---|---|
| PostgreSQL | <code># jndi.restrictedAccess=true</code><br><code># analytics.dbUsername=jasperuser</code><br><code># analytics.dbPassword=password</code><br><code># auditAnalytics.dbUsername=jasperuser</code><br><code># auditAnalytics.dbPassword=password</code> |
| MySQL | <code># jndi.restrictedAccess=true</code><br><code># analytics.dbUsername=jasperuser</code><br><code># analytics.dbPassword=password</code><br><code># auditAnalytics.dbUsername=jasperuser</code><br><code># auditAnalytics.dbPassword=password</code> |
| Oracle | <code># jndi.restrictedAccess=true</code><br><code># analytics.dbUsername=jasperuser</code><br><code># analytics.dbPassword=password</code><br><code># auditAnalytics.dbUsername=jasperuser</code><br><code># auditAnalytics.dbPassword=password</code> |
| DB2 | <code># jndi.restrictedAccess=true</code><br><code># analytics.dbUsername=jasperuser</code><br><code># analytics.dbPassword=password</code><br><code># auditAnalytics.dbUsername=jasperuser</code><br><code># auditAnalytics.dbPassword=password</code> |
| SQL Server | <code># jndi.restrictedAccess=true</code><br><code># analytics.dbUsername=jasperuser</code><br><code># analytics.dbPassword=Pass@123</code><br><code># auditAnalytics.dbUsername=jasperuser</code><br><code># auditAnalytics.dbPassword=Pass@123</code><br>![](images/note-icon-ns-e85f88.png)    The password for SQL Server must be a combination of a special character, a number, an uppercase, and a lower case character. |
| ![](images/note-icon-ns-e85f88.png) | The password for SQL Server must be a combination of a special character, a number, an uppercase, and a lower case character. |
| ![](images/note-icon-ns-e85f88.png)    Once the database is created, you must create read-only users. For details, refer to Create Read-only Users |   |
| ![](images/note-icon-ns-e85f88.png) | Once the database is created, you must create read-only users. For details, refer to Create Read-only Users |

Each `sample_conf/<dbType>_master.properties` file contains the properties and appropriate sample values.

You can enable JNDI restricted access while deploying JasperReports Server on Tomcat or JBoss EAP or Wildfly. For details, refer to the JasperReports® Server Security Guide.

## Create Read-only Users

The following table lists the database and the respective steps to create read-only users:

****

| Database | Steps to create read-only users |
|---|---|
| PostgreSQL | Create user:<br><code>CREATE USER postgres WITH PASSWORD &#x27;postgres&#x27;;</code><br>Assign read-only permissions:<br><code>GRANT CONNECT ON DATABASE jasperserver TO jasperuser;</code><br><code>GRANT USAGE ON SCHEMA public TO jasperuser;</code><br><code>GRANT SELECT ON ALL TABLES IN SCHEMA public TO jasperuser;</code><br>![](images/note-icon-ns-e85f88.png)    The above steps are for the jasperserver database. If you use split installation follow the same steps for the jsaudit database too. |
| ![](images/note-icon-ns-e85f88.png) | The above steps are for the jasperserver database. If you use split installation follow the same steps for the jsaudit database too. |
| MySQL | Create user:<br><code>CREATE USER &#x27;jasperuser&#x27; IDENTIFIED BY &#x27;password&#x27;;</code><br>Assign read-only permissions:<br><code>GRANT SELECT ON &#42;.&#42; TO &#x27;jasperuser&#x27;;</code><br>Or<br><code>GRANT SELECT, SHOW VIEW ON &#42;.&#42; TO &#x27;&#x27;jasperuser&#x27;&#x27; IDENTIFIED BY &#x27;password&#x27;;</code> |
| Oracle | Create user:<br><code>CREATE USER jasperuser IDENTIFIED BY password;</code><br>Assign read-only permissions:<br><code>GRANT CREATE SESSION TO jasperuser;</code><br><code>GRANT READ ANY TABLE TO jasperuser;</code> |
| DB2 | Create user:<br><code>sudo useradd jasperuser</code><br><code>sudo passwd jasperuser (enter password as &#x27;password&#x27;)</code><br>Assign read-only permissions:<br>login using db2inst1/password<br>#Connect to the database<br><code>db2 connect to JSPRSRVR user db2inst1 using password</code><br>\# Create the 'read-only' role if it does not exist<br><code>db2 &quot;create role readonly&quot;</code><br>\# Retrieve the list of table names in the 'JSPRSRVR' schema and save them to a file<br><code>db2 -x &quot;SELECT tabname FROM syscat.tables WHERE tabschema = &#x27;JSPRSRVR&#x27;&quot; &gt; table&#95;list.txt</code><br>\# Grant 'SELECT' privilege for each table in the 'read-only' role<br><code>while IFS= read -r table; do</code><br><code>db2 &quot;grant select on JSPRSRVR.&#36;table to role readonly&quot;</code><br><code>done &lt; table&#95;list.txt</code><br>\# Grant the 'read-only' role to the 'jasperserver' user<br><code>db2 &quot;grant role readonly to user jasperuser&quot;</code><br>\# Clean up - remove the temporary file<br><code>rm table&#95;list.txt</code> |
| SQL Server | Create user:<br><code>CREATE LOGIN jasperuser WITH PASSWORD =’Pass@123’;</code><br><code>CREATE USER jasperuser FOR LOGIN jasperuser;</code><br>Assign read-only permissions:<br><code>ALTER ROLE db&#95;datareader ADD MEMBER jasperuser;</code> |

## Websphere Installation for Enabling JNDI Security

1. Deploy VM on the Websphere application server.
2. Log in to the Websphere console `https://<ip_address>:9043/ibm/console`, using the credentials `wasadmin` and `wasadmin`.
3. Navigate to **Resources** &gt; **JDBC** &gt; **Data Sources** &gt; **Add New JNDI Data Sources**. For details, refer to [Configuring a JDBC Provider in WebSphere](installing-the-war-file-for-websphere/procedure-for-installing-and-deploying-t.md).

    | ![](images/websphere-jndi-add-resources-638x279-ceff13.png) |
    |---|
    | *Figure 1: Add New JNDI Data Sources* |
4. Restart the Websphere server.
5. Navigate to **Applications** &gt; **Application Types** &gt; **Websphere Enterprise Application** &gt; Select your application (for example, jasperserver-pro_war) &gt; **Stop** &gt; **Start**.

    | ![](images/websphere-restart-server-3a000d.png) |
    |---|
    | *Figure 2: Restart Websphere Server* |
6. Log in to JasperReports Server and check connection to all JNDI data sources.
7. Set `hibernate.propeties=true`.

    ```
    cd
    IBM/WebSphere/AppServer/profiles/AppSrv01/installedApps/
    na2devjaspf607Node01Cell/jasperserver-pro_war.ear/jasperserver-pro.war/WEBINF/classes/
    vim hibernate.properties
    ```
8. Set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.
9. Restart the application server again and go to JasperReports Server. The test connection should fail for `jasperserver` and `jasperserverAudit` data sources.

## Weblogic Installation for JNDI Security

1. Deploy VM on the Weblogic application server.
2. Log in to the Weblogic console `http://host:port/console` using the credentials `weblogic` and `just4eng`.
3. If the console is not accessible, then start Weblogic by using the following commands:

    `sudo chmod -R 777 Oracle`

    `cd /opt/Oracle/Middleware/Oracle_Home/domains/jasper_domain/bin`

    `sudo ./startWebLogic.sh`
4. Navigate to **Domain Structure** &gt;**Services** &gt;**Data Sources**&gt;**Add AuditAnalyticsDataBase and JasperServerSystemDataBase**. For details, refer to [Procedure for Installing the WAR File for WebLogic](installing-the-war-file-for-weblogic/procedure-for-installing-the-war-file-fo.md)

    | ![](images/weblogic-jndi-add-resources-e0a783.png) |
    |---|
    | *Figure 3: Add New JNDI Data Sources* |
5. Redeploy WAR file.
6. Navigate to **Deployment**.
7. Select jasperserver-pro file and click **Update**.

    | ![](images/weblogic-restart-server-0eccdf.png) |
    |---|
    | *Figure 4: Redeploy WAR file* |
8. Log in to JasperReports Server and check the connection to all JNDI data sources.
9. Set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.
10. Update the `hibernate.properties` in `jasperserver-pro.war` file.
11. Redeploy `jasperserver-pro.war` file.
12. Go to JasperReports Server. The test connection should fail for `jasperserver` and `jasperserverAudit` data sources.

## Enabling JNDI Security post Installing JasperReports Server

1. Follow the steps in Create Read-only Users to create read-only users.
2. Update the `jasperreports server>/WEB-INF/hibernate.properties` file and set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.
3. Edit the `jasperreports server>/META-INF/context.xml` file.

    Based on the values used in Step 1, change the username and password for the following two resources:

    - jdbc/jasperserverSystemAnalytics
    - jdbc/jasperserverAuditAnalytics
4. Complete the changes and restart the application server.
5. Create a JNDI data source by using either of the following two connections:

    - jdbc/jasperserver
    - jdbc/jasperserverAudit

    A message stating `If your JNDI Data Connection has Edit/Delete access disabled, jasperserver and jasperserverAudit cannot be used for creating a new data source. Please select another JNDI connection.` is displayed.
6. Create a JNDI data source by using either of the following two connections:

    - jdbc/jasperserverSystemAnalytics
    - jdbc/jasperserverAuditAnalytics

    You should be able to create data source using these connections.
