# Databases

The following table lists databases that are supported for:

- JasperReports® Server 9.0
- Jaspersoft® Studio Pro 9.0
- JasperReports® IO Pro 4.0
- JasperReports® Web Studio Pro 3.0

| Database | Version | Type | Commercial |
|---|---|---|---|
| Bean |   |   | Certified |
| JNDI |   |   | Certified |
| Jaspersoft (Mondrian) Connection |   |   | Certified |
| XML/A Connection |   |   | Certified |
| Custom (e.g. Hibernate, XML, etc.) |   |   | Certified |
| MySQL | • 5.7.28<br>• 8.01  MySQL 8.0 Native Driver is not supported on WebLogic for this release, but MariaDB 2.5.3 driver is supported. | • Data Source<br>• Repository | Certified |
| Oracle RDBMS | • 19c | • Data Source<br>• Repository | Certified |
| PostgreSQL | • 12<br>• 13<br>• 14<br>• 15 | • Data Source<br>• Repository | Certified |
| IBM DB2 | • 11.5 | • Data Source<br>• Repository | Certified |
| Microsoft SQL Server | • 2016<br>• 2017<br>• 2019 | • Data Source<br>• Repository | Certified |
| Microsoft SQL Azure | • Latest | Data Source | Certified |
| Snowflake |   | Data Source | Compatible |
| Sybase ASE | • 15.7 | Data Source | Certified |
| Sybase SQL Anywhere | • 17 | Data Source | Certified |
| ElasticSearch2  Refer to the JasperReports Server Release Notes for limitations with ElasticSearch. | • 8.2.0 | Data Source | Certified |
| Neo4j | • 4.0.3 | Data Source | Certified |
| Google BigQuery |   | Data Source | Certified |
| TIBCO Data Virtualization | • 8.8.x | Data Source | Certified |
| AWS Athena3  Only databases under the default catalog (AwsDataCatalog) will be displayed. | • 2<br>• 3 | Data Source | Certified |
| AWS Redshift |   | Data Source | Certified |
| AWS RDS - PostgreSQL | • 12<br>• 13<br>• 14<br>• 15 | Data Source | Certified |
| REST API4 It is Compatible and tested only for Progress driver. |   | Data Source | Compatible |
| Infobright |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |
| Vertica |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |
| Greenplum Database |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |
| Ingres Vectorwise |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |
| Netezza |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |
| Teradata |   | Data Source | Compatible only if the database complies to JDBC 2.1 and later standard. |

## <sup>Big Data Certified Support (JDBC Drivers)</sup>

The following table lists JDBC Drivers that are supported for:

- JasperReports® Server 9.0
- Jaspersoft® Studio Pro 9.0
- JasperReports® IO Pro 4.0
- JasperReports® Web Studio Pro 3.0

| Data Source | Versions 5  Virtual Connections are supported only on JasperReports Server (JRS) | JasperReports Server |
|---|---|---|
| MongoDB | 6.x | Certified |
| 7 | Certified |   |
| Hive 2 | CDH 5.3 - 5.7, 5.8 - 5.16, 6.0.x - 6.2.x<br>HDP 2.3, 2.4, 2.5, 2.6, 3.0.1, 3.1.0 | Certified |
| Impala | 2.6 - 3.20<br>(CDH 5.8 - 6.2.0) | Certified |
| Cassandra | 3.0 - 3.11 | Certified |
| Spark SQL | 2.0 - 2.4.3 | Certified |
| Salesforce |   | Certified |
| DataStax Enterprise | • 6.0<br>• 6.8 | Compatible |

## JDBC/SQL Support Note

JasperReports Server data Domains (which dynamically generate queries) work with any JDBC 2.1 and SQL-92 or higher compliant data source.
