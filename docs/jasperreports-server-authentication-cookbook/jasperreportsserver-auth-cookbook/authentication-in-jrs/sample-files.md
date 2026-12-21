---
title: "Locating and Working With Sample Files"
---

# Locating and Working With Sample Files

All Spring Security configuration files are located in the JasperReports Server web application deployed in an application server. In general, all of the sample files for external authentication are located in the &lt;js‑install>/samples/externalAuth-sample-config directory. Unless otherwise specified, all file names mentioned in this guide are located in this directory.

## Deploying Configuration Files

To configure JasperReports Server to work with external authentication, you need to create and deploy an external configuration file as follows:

1. Create or copy a file and name it in the form applicationContext-&lt;customName>.xml, for example, applicationContext-externalAuth-LDAP.xml. JasperReports Server includes sample files for some implementations, for example, LDAP, CAS, and an external JDBC database, in the &lt;js‑install>/samples/externalAuth-sample-config/ directory.
2. Edit the file and create and configure the bean properties correctly for your deployment, as described in the following sections.
3. Place the correctly configured applicationContext-&lt;customName>.xml file in the &lt;js-webapp>/WEB-INF directory.

## <a id="web-inf_directory"></a>WEB-INF Directory Location

Depending on your deployment and your needs, there are several ways to work with configuration files:

| Deployment | &lt;js-webapp>/WEB-INF File Location |
| --- | --- |
| Installed server | Once you've installed your server, either through a platform installer or any other deployment, the configuration files are deployed in the application server. The location depends on the application server where you installed JasperReports Server. If you used the bundled Apache Tomcat application server, the modified configuration files should be placed in:<br>&lt;js-webapp>/WEB-INF = &lt;js-install>/apache-tomcat/webapps/jasperserver\[-pro\]/WEB-INF<br>After modifying the configuration files, restart the application server to use the settings. |
| WAR file distribution | When you download the WAR file distribution, you can customize your deployment of JasperReports Server and possibly install it on several machines. You can find the WAR file in the following location:<br>&lt;js-webapp> = &lt;js-install>/jasperserver\[-pro\].war<br>After modifying the WAR file distribution, you need to redeploy it to your application server, as described in the *JasperReports Server Installation Guide*. But every time you redeploy your modified WAR file, external authentication is pre-configured. |
| Source code | The JasperReports Server source code contains the XML source of the configuration files. If you maintain other customizations in the source code, you can modify the configuration files for external authentication. The modified configuration files for source code are placed in:<br>&lt;js-webapp>/WEB-INF = &lt;js-src>/jasperserver/jasperserver-war/src/main/webapp/WEB-INF<br>When building the source, these files are copied into the WAR file that you must then deploy into a running application server. See the *JasperReports Server Source Build Guide* for more information. |

!!! note "Note"

    When working with the WAR file distribution or source code, you usually modify the files in an installed server for testing. But after testing, you copy the changes into your WAR file or source code.

When working with the WAR file distribution or servers installed in application servers other than Apache Tomcat, the WAR file is kept as a single archive file from which you must extract, modify and replace the files. The following code sample shows one way to do this from the command line.

```
cd <js-webapp>
"%JAVA_HOME%\bin\jar" xf jasperserver[-pro].war <path/filename>
<edit> <path\filename>
"%JAVA_HOME%\bin\jar" uf jasperserver[-pro].war <path/filename>
delete <path\filename>
```

In this sample:

- `<path/filename>` refers to the relative path and name of the file to modify within the WAR file
- `-pro` is part of the WAR file name if you installed a commercial edition of JasperReports Server.
