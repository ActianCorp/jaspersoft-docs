---
title: "Location of Interpreted Files"
---

# Location of Interpreted Files

Interpreted files are located in the JasperReports Server web application, known as &lt;js‑webapp>. Depending on your deployment and your needs, there are several ways to work with the interpreted files, which in turn determine the definition of &lt;js-webapp> that you use.

| File Location | &lt;js-webapp> Path |
| --- | --- |
| Installed server | Once you have installed your server, either through a platform installer or any other deployment, the files are deployed in a running application server. The location depends on the application server where you installed JasperReports Server. If you used the bundled Apache Tomcat application server, the files are located in:<br>`<js-webapp> = <js-install>/apache-tomcat/webapps/jasperserver[-pro]`<br>For other application servers, see [Customizing WAR Files](customizing-war-files.md).<br>After modifying the UI files (except CSS), reload the web app to see the changes. This is the easiest way to customize files, because you can see your changes almost immediately. However, your changes are limited to this one instance of the server. |
| WAR file distribution | When you download the WAR (web archive) file distribution, you can customize your deployment of JasperReports Server and possibly install it on several machines. The WAR file distribution also includes the UI files in the following location:<br>`<js-webapp> = <js-install>/jasperserver[-pro].war`<br>To modify files with the WAR file, see [Customizing WAR Files](customizing-war-files.md). After modifying the WAR file distribution, you need to deploy it to your application server, as described in the *JasperReports Server Installation Guide*. But every time you redeploy your modified WAR file, your UI changes are included. |
| Source code | The JasperReports Server source code also contains the original versions of the interpreted files. If you maintain other customizations in the source code, you can modify the UI files as well. The files in the source code are located in:<br>`<js-webapp> = <js-src>/jasperserver/jasperserver-war/src/main/webapp`<br>When building the source, these files are copied into the WAR file that you must then deploy into a running application server. See the *JasperReports Server Source Build Guide* for more information. The advantage of working with the source code is that you can always generate the server with your customized UI files. |

!!! note "Note"

    When working with the WAR file distribution or source code, you usually modify files in an installed server for testing. But after testing, you copy the changes into your WAR file or source code.
