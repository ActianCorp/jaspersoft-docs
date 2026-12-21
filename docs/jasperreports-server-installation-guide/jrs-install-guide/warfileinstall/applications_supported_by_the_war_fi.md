---
title: "Applications Supported by the WAR File Distribution"
---

# <a id="warfiledist_4279087660_1139543"></a>Applications Supported by the WAR File Distribution

## Database and Application Server Support

The instructions in this and subsequent chapters support the following configurations:

<table markdown="1">
<tr>
<td markdown="span">Database</td>
<td markdown="span">Application Server</td>
<td markdown="span">Instructions Located In</td>
</tr>
<tr>
<td rowspan="3" markdown="span">PostgreSQL<br>MySQL<br>DB2<br>Oracle<br>SQL Server</td>
<td markdown="span">Apache Tomcat<br>JBossEAP/Wildfly</td>
<td markdown="span">Current chapter</td>
</tr>
<tr>
<td markdown="span">WebSphere</td>
<td markdown="span">[Installing the WAR File for WebSphere](../websphere/websphere_intro.md#warwebsphere_3111387327_1010059)</td>
</tr>
<tr>
<td markdown="span">WebLogic</td>
<td markdown="span">[Installing the WAR File for WebLogic](../weblogic/warweblogic.md#warweblogic_2240874278_1012006)</td>
</tr>
</table>

Jaspersoft recommends that you use Apache Tomcat with PostgreSQL as your repository, unless you have a strong reason to use another configuration. For version information about JVMs, application servers, databases, operating systems, and browsers, refer to the *JasperReports Server Supported Platform Datasheet*.

## Operating System Support for Bash Shell

JasperReports Server is a Java Web Application, which supports all operating system platforms where Java is fully supported. However, for the `js-install` shell scripts (described in the section below), the default shell required is the bash shell. Here is a list of shells required:

| Operating System | Required Shell for js-install scripts | System Default Shell | Script to Run |
| --- | --- | --- | --- |
| Windows | CMD shell | CMD shell | `js-install``.bat` |
| Linux | Bash shell | Bash shell | `js-install``.sh` |
| Solaris | Bash shell | Korn shell (ksh) | `js-install``.sh` |
| IBM AIX | Bash shell | Korn shell (ksh) | `js-install``.sh` |
| HP UX | Bash shell | Posix shell (posix/sh) | `js-install``.sh` |
| FreeBSD | Bash shell | C shell (tcsh) | `js-install``.sh` |
