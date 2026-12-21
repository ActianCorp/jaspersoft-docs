---
title: "Configuring Other Database Connections"
---

# <a id="warweblogic_2240874278_1127491"></a>Configuring Other Database Connections

## <a id="vendor_connections"></a>Configuring Databases Drivers

Use these settings to connect to a database other than PostgreSQL using the database vendor's driver.

### Configuring a MySQL Connection

| Database Setting | Value |
| --- | --- |
| Host | localhost |
| Name or SID | For JasperServerDataBase: jasperserver<br>For AuditDataBase:<br>- For Compact installation: jasperserver<br>- For Split installation: jsaudit |
| User | root |
| Password | password |
| Port | 3306 |
| characterEncoding | UTF-8 |
| autoReconnect | true |
| tinyInt1isBit | false |
| autoReconnectForPools | true |
| Hibernate Dialect | MySQLInnoDBDialect |
| Quartz Driver Delegate | StdJDBCDelegate |

Enter the following for **Test Table Name** in [Step 19](weblogic_install_procedure.md#step_test_table):

| Parameter Name | JasperReports Server | JasperReports Server Audit | JasperServerSystemDataBase | AuditAnalyticsDataBase | Foodmart | Sugar CRM |
| --- | --- | --- | --- | --- | --- | --- |
| Name | JasperServerDataBase | AuditDataBase | Jasper Server System DataBase | Audit Analytics DataBase | FoodmartDataBase | SugarcrmDataBase |
| User | root | root | jasperuser | jasperuser | foodmart | sugarcrm |
| Test Table Name | JIReportJob | JIAuditEvent | JIReportJob | JIAuditEvent | account | accounts |

### Configuring an Oracle Connection

To use the Oracle driver, enter the following properties:

| Database Setting | Value |
| --- | --- |
| Host | localhost |
| Name or SID | Orcl |
| User | For JasperServerDataBase: jasperserver<br>For AuditDataBase:<br>- For Compact installation: jasperserver<br>- For Split installation: jsaudit |
| Password | password |
| Port | 1521 |
| Hibernate Dialect | OracleJICustomDialect |
| Quartz Driver Delegate | StdJDBCDelegate |

Enter the following for **Test Table Name** in [Step 19](weblogic_install_procedure.md#step_test_table):

| Parameter Name | JasperReports Server | JasperReports Server Audit | JasperServerSystemDataBase | AuditAnalyticsDataBase | Foodmart | Sugar CRM |
| --- | --- | --- | --- | --- | --- | --- |
| Name | JasperServerDataBase | AuditDataBase | Jasper Server System DataBase | Audit Analytics DataBase | FoodmartDataBase | SugarcrmDataBase |
| User | jasperserver | For Compact installation: jasperserver<br>For Split installation: jsaudit | jasperuser | jasperuser | foodmart | sugarcrm |
| Test Table Name | DUAL | DUAL | DUAL | DUAL | DUAL | DUAL |

### Configuring a DB2 Connection

To use the DB2 driver, enter the properties below.

<table markdown="1">
<tr>
<th markdown="span">Database Setting</th>
<th markdown="span">JasperReports <br>Server</th>
<th markdown="span">JasperReports Server Audit</th>
<th markdown="span">Foodmart</th>
<th markdown="span">Sugar CRM</th>
</tr>
<tr>
<td markdown="span">Host</td>
<td colspan="4" markdown="span">localhost</td>
</tr>
<tr>
<td markdown="span">Name or SID</td>
<td markdown="span">JSPRSRVR</td>
<td markdown="span">For Compact installation: JSPRSRVR<br>For Split installation: JSAUDIT</td>
<td markdown="span">foodmart</td>
<td markdown="span">sugarcrm</td>
</tr>
<tr>
<td markdown="span">currentSchema</td>
<td markdown="span">JSPRSRVR</td>
<td markdown="span">For Compact installation: JSPRSRVR<br>For Split installation: JSAUDIT</td>
<td markdown="span">FOODMART</td>
<td markdown="span">SUGARCRM</td>
</tr>
<tr>
<td markdown="span">User</td>
<td colspan="4" markdown="span">db2inst1</td>
</tr>
<tr>
<td markdown="span">Password</td>
<td colspan="4" markdown="span">password</td>
</tr>
<tr>
<td markdown="span">Port</td>
<td colspan="4" markdown="span">50000</td>
</tr>
<tr>
<td markdown="span">Hibernate Dialect</td>
<td colspan="4" markdown="span">DB2JICustomDialect</td>
</tr>
<tr>
<td markdown="span">Quartz Driver Delegate</td>
<td colspan="4" markdown="span">DB2v8Delegate</td>
</tr>
</table>

Enter the following for **Test Table Name** in [Step 19](weblogic_install_procedure.md#step_test_table):

| Parameter Name | JasperReports Server | JasperReports Server Audit | Foodmart | Sugar CRM |
| --- | --- | --- | --- | --- |
| Name | JasperServerDataBase | AuditDataBase | FoodmartDataBase | SugarcrmDataBase |
| User | db2inst1 | db2inst1 | foodmart | sugarcrm |
| Test Table Name | JIREPORTJOB | JIREPORTJOB | ACCOUNT | ACCOUNTS |

### Configuring a SQL Server Connection

To use the SQL Server driver, enter the following properties:

| Database Setting | SQL Server |
| --- | --- |
| Host | localhost |
| Name or SID | For JasperServerDataBase:<br>jasperserver<br>For AuditDataBase:<br>- For Compact installation: jasperserver<br>- For Split installation: jsaudit |
| User | sa |
| Password | sa |
| Port | 1433 |
| Hibernate Dialect | SQLServerJICustomDialect |
| Quartz Driver Delegate | StdJDBCDelegate |

Enter the following for **Test Table Name** in [Step 19](weblogic_install_procedure.md#step_test_table):

| Parameter Name | JasperReports Server | JasperReports Server Audit | JasperServerSystemDataBase | AuditAnalyticsDataBase | Foodmart | Sugar CRM |
| --- | --- | --- | --- | --- | --- | --- |
| Name | JasperServerDataBase | AuditDataBase | JasperServer System DataBase | Audit Analytics DataBase | FoodmartDataBase | SugarcrmDataBase |
| User | sa | sa | jasperuser | jasperuser | foodmart | sugarcrm |
| Test Table Name | jireportjob | jireportjob | jireportjob | jireportjob | account | accounts |
