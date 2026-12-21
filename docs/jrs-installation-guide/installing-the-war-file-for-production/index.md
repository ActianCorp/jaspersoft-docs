# Installing the WAR File for Production

For production environments, use the stand-alone WAR file distribution to install the JasperReports Server application. Download the WAR file distribution from [[Jaspersoft Technical Support](https://www.jaspersoft.com/support) (https://www.jaspersoft.com/support)](http://support.jaspersoft.com) or contact your sales representative.

The WAR file distribution contains the JasperReports Server web archive file and the scripts to create and load the database. With the integration JasperReports Server and JasperReports Web Studio, two application WAR files, `jrws-jrio.war` and `jrws-repository.war`, are added to the WAR file distribution.

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    JasperReports Web Studio is the visual designer for creating and editing report templates for the reporting engine and the whole Jaspersoft family of products. It uses an open-source library to produce dynamic content and rich data visualizations. It comes as a web-based alternative to Jaspersoft Studio, the desktop application, which is the most complete and powerful designer for JasperReports templates. |
|---|---|

**Important Java Development Kit (JDK) 17 note**: As of release 8.2, only Tomcat 9.0.x (the latest available) is supported by JasperReports Server on a system with JDK 17. An additional installation step is required on a system with JDK 17, which requires adding the JAVA_OPTS environment variable.

This chapter describes how to install the WAR file on the Apache Tomcat and JBossEAP/Wildfly application servers. For other application servers, see [Installing the WAR File for WebLogic](../installing-the-war-file-for-weblogic/index.md) or [Installing the WAR File for WebSphere](../installing-the-war-file-for-websphere/index.md).  For a list of supported JDK/JVMs, application servers, databases, operating systems, and browsers, refer to the *TIBCO JasperReports® Server Supported Platform Datasheet*.

This chapter contains the following sections:

- [WAR File Distribution](war-file-distribution.md)
- [Applications Supported by the WAR File Distribution](applications-supported-by-the-war-file-d.md)
- [Installing the WAR File Using js-install Scripts](installing-the-war-file-using-js-install.md)
- [Additional Steps for Using DB2 and js-install Scripts](additional-steps-for-using-db2-and-js-in.md)
- [Starting the Server](starting-the-server.md)
- [Logging into the Server](logging-into-the-server.md)
- [Troubleshooting Your Server Configuration](troubleshooting-your-server-configuratio.md)
- [Installing the WAR File Manually](installing-the-war-file-manually.md)
