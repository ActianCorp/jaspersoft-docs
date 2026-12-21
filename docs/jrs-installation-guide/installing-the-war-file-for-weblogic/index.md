# Installing the WAR File for WebLogic

JasperReports Server supports deployment on the WebLogic Application Server, but requires its own database to store information such as users, organizations, and the repository. WebLogic users need the WAR file distribution to install JasperReports Server. Download the WAR file distribution from [Jaspersoft Technical Support](https://www.jaspersoft.com/support) (https://www.jaspersoft.com/support) or contact your sales representative. The WAR file distribution comes in a file named js-jrs\_9.0.0\_bin.zip.

The WAR file distribution includes two sample databases containing data for optional demos. For evaluation, we recommend you install the sample databases. In a production environment, we advise against installing sample data of any kind. You create and initialize the required repository database and the optional sample databases before deploying JasperReports Server in WebLogic. The WebLogic administrator uses the WebLogic Administrative Console or domain config.xml to deploy JasperReports Server.

This chapter contains the following sections:

- [Procedure for Installing the WAR File for WebLogic](procedure-for-installing-the-war-file-fo.md)
- [Setting Java Properties](setting-java-properties.md)
- [Configuring Other Database Connections](configuring-other-database-connections.md)
- [Starting the Server](starting-the-server.md)
- [Logging into the Server](logging-into-the-server.md)
- [Configuring Report Scheduling](configuring-report-scheduling.md)
- [Restarting the Server](restarting-the-server.md)
- [Updating XML/A Connection Definitions (Optional)](updating-xml-a-connection-definitions-op.md)
- [Troubleshooting Your JasperReports Server Configuration](troubleshooting-your-jasperreports-serve.md)
