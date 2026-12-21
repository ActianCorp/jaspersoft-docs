---
title: "Enabling Java Naming and Directory Interface (JNDI) Security"
---

# Enabling Java Naming and Directory Interface (JNDI) Security

Enabling JNDI security or restricted access provides access-control to data sources. With JNDI restricted access, read-only access is provided to data sources.

This chapter includes the following sections:

- [Additional Buildomatic Configuration for JNDI Security Installation Upgrade](#Addition_JNDI_Restricted_Access)
- [Create Read-only Users](#Create_read-only_database_uers)
- [Websphere Installation for Enabling JNDI Security](#Websphere_installation_for_JNDI)
- [Weblogic Installation for JNDI Security](#Weblogic_installation_for_JNDI)
- [Enabling JNDI Security post Installing JasperReports Server](#Enable_JNDI_psot_Installation)

## <a id="Addition_JNDI_Restricted_Access"></a>Additional Buildomatic Configuration for JNDI Security Installation Upgrade

The `default_master.properties` file handles the configuration for the JNDI security  installation upgrade.

To configure the `default_master.properties` file for the JNDI security  installation upgrade:

- Edit the `default_master.properties` file to configure settings specific to your database and application server.

Look for the line **Disable Edit/Delete access to jasperserver and jasperserverAudit JNDI connections** and uncomment the settings listed in [Sample Values for the default_master.properties File for JNDI Restricted Access Installation](#Sample_Values_for_the_default_master.properties__for_JNDI_Restricted_Access_Installation_File).

For example: To uncomment `#jndi.restrictedAccess=true`, change it to `jndi.restrictedAccess=true`.

[Sample Values for the default_master.properties File for JNDI Restricted Access Installation](#Sample_Values_for_the_default_master.properties__for_JNDI_Restricted_Access_Installation_File) lists the settings that you need to uncomment with sample values for each supported database.

**<a id="Sample_Values_for_the_default_master.properties__for_JNDI_Restricted_Access_Installation_File"></a>Sample Values for the default_master.properties File for JNDI Restricted Access Installation**

<table markdown="1">
<tr>
<td markdown="span">Database</td>
<td markdown="span">Sample Property Values</td>
</tr>
<tr>
<td markdown="span">PostgreSQL</td>
<td markdown="span">`# jndi.restrictedAccess=true`<br>`# analytics.dbUsername=jasperuser`<br>`# analytics.dbPassword=password`<br>`# auditAnalytics.dbUsername=jasperuser`<br>`# auditAnalytics.dbPassword=password`</td>
</tr>
<tr>
<td markdown="span">MySQL</td>
<td markdown="span">`# jndi.restrictedAccess=true`<br>`# analytics.dbUsername=jasperuser`<br>`# analytics.dbPassword=password`<br>`# auditAnalytics.dbUsername=jasperuser`<br>`# auditAnalytics.dbPassword=password`</td>
</tr>
<tr>
<td markdown="span">Oracle</td>
<td markdown="span">`# jndi.restrictedAccess=true`<br>`# analytics.dbUsername=jasperuser`<br>`# analytics.dbPassword=password`<br>`# auditAnalytics.dbUsername=jasperuser`<br>`# auditAnalytics.dbPassword=password`</td>
</tr>
<tr>
<td markdown="span">DB2</td>
<td markdown="span">`# jndi.restrictedAccess=true`<br>`# analytics.dbUsername=jasperuser`<br>`# analytics.dbPassword=password`<br>`# auditAnalytics.dbUsername=jasperuser`<br>`# auditAnalytics.dbPassword=password`</td>
</tr>
<tr>
<td markdown="span">SQL Server</td>
<td markdown="span">`# jndi.restrictedAccess=true`<br>`# analytics.dbUsername=jasperuser`<br>`# analytics.dbPassword=Pass@123`<br>`# auditAnalytics.dbUsername=jasperuser`<br>`# auditAnalytics.dbPassword=Pass@123`<br>!!! note "Note" The password for SQL Server must be a combination of a special character, a number, an uppercase, and a lower case character.</td>
</tr>
<tr>
<td colspan="2" markdown="span">!!! note "Note" Once the database is created, you must create read-only users. For details, refer to [Create Read-only Users](#Create_read-only_database_uers)</td>
</tr>
</table>

Each `sample_conf/<dbType>_master.properties` file contains the properties and appropriate sample values.

You can enable JNDI restricted access while deploying JasperReports Server on Tomcat or JBoss EAP or WildFly. For details, refer to the JasperReports® Server Security Guide.

## <a id="Create_read-only_database_uers"></a>Create Read-only Users

The following table lists the database and the steps to create read-only users:

| Database | Steps to create read-only users |
| --- | --- |
| PostgreSQL | Create user:<br>`CREATE USER postgres WITH PASSWORD 'postgres';`<br>Assign read-only permissions:<br>`GRANT CONNECT ON DATABASE jasperserver TO jasperuser;`<br>`GRANT USAGE ON SCHEMA public TO jasperuser;`<br>`GRANT SELECT ON ALL TABLES IN SCHEMA public TO jasperuser;`<br>!!! note "Note" The above steps are for the jasperserver database. If you use split installation follow the same steps for the jsaudit database too. |
| MySQL | Create user:<br>`CREATE USER 'jasperuser' IDENTIFIED BY 'password';`<br>Assign read-only permissions:<br>`GRANT SELECT ON *.* TO 'jasperuser';`<br>Or<br>`GRANT SELECT, SHOW VIEW ON *.* TO ''jasperuser'' IDENTIFIED BY 'password';` |
| Oracle | Create user:<br>`CREATE USER jasperuser IDENTIFIED BY password;`<br>Assign read-only permissions:<br>`GRANT CREATE SESSION TO jasperuser;`<br>`GRANT READ ANY TABLE TO jasperuser;` |
| DB2 | Create user:<br>`sudo useradd jasperuser`<br>`sudo passwd jasperuser (enter password as 'password')`<br>Assign read-only permissions:<br>login using db2inst1/password<br>#Connect to the database<br>`db2 connect to JSPRSRVR user db2inst1 using password`<br>\# Create the 'read-only' role if it does not exist<br>`db2 "create role readonly"`<br>\# Retrieve the list of table names in the 'JSPRSRVR' schema and save them to a file<br>`db2 -x "SELECT tabname FROM syscat.tables WHERE tabschema = 'JSPRSRVR'" > table_list.txt`<br>\# Grant 'SELECT' privilege for each table in the 'read-only' role<br>`while IFS= read -r table; do`<br>`db2 "grant select on JSPRSRVR.$table to role readonly"`<br>`done < table_list.txt`<br>\# Grant the 'read-only' role to the 'jasperserver' user<br>`db2 "grant role readonly to user jasperuser"`<br>\# Clean up - remove the temporary file<br>`rm table_list.txt` |
| SQL Server | Create user:<br>`CREATE LOGIN jasperuser WITH PASSWORD =’Pass@123’;`<br>`CREATE USER jasperuser FOR LOGIN jasperuser;`<br>Assign read-only permissions:<br>`ALTER ROLE db_datareader ADD MEMBER jasperuser;` |

## <a id="Websphere_installation_for_JNDI"></a>Websphere Installation for Enabling JNDI Security

1. Deploy the VM on the Websphere application server.
2. Log in to the Websphere console `https://<ip_address>:9043/ibm/console`, using the credentials `wasadmin` and `wasadmin`.
3. Navigate to **Resources > JDBC > Data Sources > Add New JNDI Data Sources**. For details, refer to [Configuring a JDBC Provider in WebSphere](../websphere/websphere_install_procedure.md#warwebsphere_3111387327_1138697).

    <figure markdown="span">
      ![](../../assets/content/resources/images/websphere-jndi-add-resources_638x279.png)
      <figcaption markdown="span">*Figure 1:* Add New JNDI Data Sources</figcaption>
    </figure>
4. Restart the Websphere server.
5. Navigate to **Applications > Application Types > Websphere Enterprise Application >** Select your application (for example, `jasperserver-pro_war`) **> Stop > Start**.

    <figure markdown="span">
      ![](../../assets/content/resources/images/websphere-restart-server.png)
      <figcaption markdown="span">*Figure 2:* Restart Websphere Server</figcaption>
    </figure>
6. Log in to JasperReports Server and check the connection to all JNDI data sources.
7. Set `hibernate.propeties=true`.

    ```
    cd
    IBM/WebSphere/AppServer/profiles/AppSrv01/installedApps/na2devjaspf607Node01Cell/jasperserver-pro_war.ear/jasperserver-pro.war/WEBINF/classes/
    vim hibernate.properties
    ```
8. Set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.
9. Restart the application server again and go to JasperReports Server. The test connection should fail for `jasperserver` and `jasperserverAudit` data sources.

## <a id="Weblogic_installation_for_JNDI"></a>Weblogic Installation for JNDI Security

1. Deploy the VM on the Weblogic application server.

2. Log in to the Weblogic console `http://host:port/console` using the credentials `weblogic` and `just4eng`.

3. If the console is not accessible, then start Weblogic by using the following commands:

    `sudo chmod -R 777 Oracle`

    `cd /opt/Oracle/Middleware/Oracle_Home/domains/jasper_domain/bin`

    `sudo ./startWebLogic.sh`

4. Navigate to **Domain Structure> Services> Data Sources>Add AuditAnalyticsDataBase and JasperServerSystemDataBase**. For details, refer to [Procedure for Installing the WAR File for WebLogic](../weblogic/weblogic_install_procedure.md#warweblogic_2240874278_65873)

    <figure markdown="span">
      ![](../../assets/content/resources/images/weblogic-jndi-add-resources.png)
      <figcaption markdown="span">*Figure 3:* Add New JNDI Data Sources</figcaption>
    </figure>

5. Redeploy WAR file.

6. Navigate to **Deployment**.

7. Select `jasperserver-pro` file and click **Update**.

    <figure markdown="span">
      ![](../../assets/content/resources/images/weblogic-restart-server.png)
      <figcaption markdown="span">*Figure 4:* Redeploy WAR file</figcaption>
    </figure>

8. Log in to JasperReports Server and check the connection to all JNDI data sources.

9. Set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.

10. Update the `hibernate.properties` in `jasperserver-pro.war` file.

11. Redeploy the `jasperserver-pro.war` file.

12. Go to JasperReports Server. The test connection should fail for `jasperserver` and `jasperserverAudit` data sources.

## <a id="Enable_JNDI_psot_Installation"></a>Enabling JNDI Security post Installing JasperReports Server

1. Follow the steps in [Create Read-only Users](#Create_read-only_database_uers) to create read-only users.

2. Update the `jasperreports server>/WEB-INF/hibernate.properties` file and set `metadata.hibernate.jndi.restrictedAccess.enabled=true`.

3. Edit the `jasperreports server>/META-INF/context.xml` file.

    Based on the values used in Step 1, change the username and password for the following two resources:

    - `jdbc/jasperserverSystemAnalytics`
    - `jdbc/jasperserverAuditAnalytics`

4. Complete the changes and restart the application server.

5. Create a JNDI data source by using either of the following two connections:

    - `jdbc/jasperserver`
    - `jdbc/jasperserverAudit`

    A message stating `If your JNDI Data Connection has Edit/Delete access disabled, jasperserver and jasperserverAudit cannot be used for creating a new data source. Please select another JNDI connection.` is displayed.

6. Create a JNDI data source by using either of the following two connections:

    - `jdbc/jasperserverSystemAnalytics`
    - `jdbc/jasperserverAuditAnalytics`

    You should be able to create data source using these connections.
