---
title: "Java Options and JasperServer License Details"
---

# Java Options and JasperServer License Details

## <a id="appendices_1969086674_1153623"></a>Setting Java JVM Options

To run properly, JasperReports Server needs more Java memory than the default settings. But for development work, the settings can be simpler than those recommended for production. For full information on recommended JAVA_OPTS settings, see the *JasperReports Server Installation Guide*.

### Tomcat and JBoss JVM Options

Here are some typical settings for JVM options that affect JasperReports Server. For space reasons, some of the options are displayed on multiple lines; make sure you set all options. These are the minimum recommended options; you may need to increase the JVM memory assignment according to your usage.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">JVM Options on Windows</td>
</tr>
<tr>
<td markdown="span">Options for all app servers</td>
<td markdown="span">set JAVA_OPTS=%JAVA_OPTS% -Xms2048m -Xmx4096m<br>set JAVA_OPTS=%JAVA_OPTS% -Xss2m -XX:+UseConcMarkSweepGC</td>
</tr>
<tr>
<td markdown="span">Java 17</td>
<td markdown="span">set JAVA_OPTS=%JAVA_OPTS% --add-opens java.base/java.io=ALL-UNNAMED -<br>-add-opens java.base/java.lang.ref=ALL-UNNAMED --add-opens<br>java.base/java.lang=ALL-UNNAMED --add-opens<br>java.base/java.nio.channels.spi=ALL-UNNAMED --add-opens<br>java.base/java.nio.channels=ALL-UNNAMED --add-opens<br>java.base/java.nio=ALL-UNNAMED --add-opens<br>java.base/java.security=ALL-UNNAMED --add-opens<br>java.base/java.text=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent.locks=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent=ALL-UNNAMED --add-opens<br>java.base/java.util.regex=ALL-UNNAMED --add-opens<br>java.base/java.util=ALL-UNNAMED --add-opens<br>java.base/javax.security.auth.login=ALL-UNNAMED --add-opens<br>java.base/javax.security.auth=ALL-UNNAMED --add-opens<br>java.base/jdk.internal.access.foreign=ALL-UNNAMED --add-opens<br>java.base/sun.net.util=ALL-UNNAMED --add-opens<br>java.base/sun.nio.ch=ALL-UNNAMED --add-opens<br>java.rmi/sun.rmi.transport=ALL-UNNAMED --add-opens<br>java.base/sun.util.calendar=ALL-UNNAMED</td>
</tr>
<tr>
<td markdown="span">For Oracle</td>
<td markdown="span">set JAVA_OPTS=%JAVA_OPTS% -Doracle.jdbc.defaultNChar=true</td>
</tr>
</table>

JasperReports Server doesn’t provide a virtual X frame buffer on Linux. If your Linux applications are graphical, set the `‑Djava.awt.headless=true` to prevent Java from trying to connect to an X-Server for image processing.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">JVM Options on Linux and Mac OSX</td>
</tr>
<tr>
<td markdown="span">Options for all app servers</td>
<td markdown="span">export JAVA_OPTS="$JAVA_OPTS -Xms2048m -Xmx4096m"<br>export JAVA_OPTS="$JAVA_OPTS -Xss2m"<br>export JAVA_OPTS="$JAVA_OPTS -XX:+UseConcMarkSweepGC"</td>
</tr>
<tr>
<td markdown="span">Java 17</td>
<td markdown="span">export JAVA_OPTS="$JAVA_OPTS<br>UNNAMED --add-opens java.base/java.lang.ref=ALL-UNNAMED --add-opens<br>java.base/java.lang=ALL-UNNAMED --add-opens<br>java.base/java.nio.channels.spi=ALL-UNNAMED --add-opens<br>java.base/java.nio.channels=ALL-UNNAMED --add-opens<br>java.base/java.nio=ALL-UNNAMED --add-opens<br>java.base/java.security=ALL-UNNAMED --add-opens<br>java.base/java.text=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent.locks=ALL-UNNAMED --add-opens<br>java.base/java.util.concurrent=ALL-UNNAMED --add-opens<br>java.base/java.util.regex=ALL-UNNAMED --add-opens<br>java.base/java.util=ALL-UNNAMED --add-opens<br>java.base/javax.security.auth.login=ALL-UNNAMED --add-opens<br>java.base/javax.security.auth=ALL-UNNAMED --add-opens<br>java.base/jdk.internal.access.foreign=ALL-UNNAMED --add-opens<br>java.base/sun.net.util=ALL-UNNAMED --add-opens<br>java.base/sun.nio.ch=ALL-UNNAMED --add-opens<br>java.rmi/sun.rmi.transport=ALL-UNNAMED --add-opens<br>java.base/sun.util.calendar=ALL-UNNAMED</td>
</tr>
<tr>
<td markdown="span">For Oracle</td>
<td markdown="span">export JAVA_OPTS="$JAVA_OPTS -Doracle.jdbc.defaultNChar=true"</td>
</tr>
</table>

You can set JVM options in a number of ways. For example, you can add your `JAVA_OPTS` settings to these files:

| File | Add JVM Options Below the Lines Shown Here: |
| --- | --- |
| &lt;tomcat>\\bin\\setclasspath.bat | set JAVA_ENDORSED_DIRS=%BASEDIR%\\common\\endorsed |
| &lt;tomcat>/bin/setclasspath.sh | JAVA_ENDORSED_DIRS="$BASEDIR"/common/endorsed |
| &lt;tomcat>/bin/setenv.bat or<br>&lt;tomcat>/bin/setenv.sh | JAVA_OPTS setting can go anywhere in this file. |
| &lt;jboss>\\bin\\standalone.conf.bat<br>&lt;jboss>/bin/standalone.conf | set JAVA_OPTS=%JAVA_OPTS% -Dprogram.name=%PROGNAME%<br>or<br>export JAVA_OPTS="$JAVA_OPTS -Dprogram.name=$PROGNAME" |

!!! note "Note"

    For information on recommended `JAVA_OPTS` settings for all certified application servers, please refer to the *JasperReports Server Installation Guide*.

## <a id="appendices_1969086674_1177208"></a>Configuring the JasperReports Server License File

Commercial editions of JasperReports Server require a license file. The source code includes an evaluation license. You can use this license or replace it with the one you received from [Jaspersoft Technical Support](https://www.jaspersoft.com/support) or your sales representative.

### Configuring the License for All Application Servers

The main source build section describes placing a license in the home folder of the user running the application server. See [Put jaspersoft.jrs.license in Place](building_jasperreports_server_source.md#chapters_4129060494_1085786).

### Configure the License in the Tomcat Scripts

If you would like to locate your jaspersoft.jrs.license in a specific folder, you can set a Java property in the shell script files used to control Tomcat.

JasperReports Server will look for a property named `js.license.directory` and use that folder as the location to find the `jaspersoft.jrs.license` file.

For instance, if you want to point JasperReports Server to the license file in the root of the source package, update the following shell script:

|   |   |
| --- | --- |
| Windows: | &lt;tomcat>\\bin\\setclasspath.bat |
| Linux: | &lt;tomcat>/bin/setclasspath.sh |

And you could update the file with the following setting:

|   |   |
| --- | --- |
| Windows: | set JAVA_OPTS=%JAVA_OPTS% "-Djs.license.directory=&lt;js-src>" |
| Linux: | export JAVA_OPTS=$JAVA_OPTS -Djs.license.directory="&lt;js-src>" |

The `jaspersoft.jrs.license` file can reside anywhere on the file system that's accessible from your application server. The `js.license.directory` setting should point to the folder containing the `jaspersoft.jrs.license`.

!!! note "Note"

    You'll find more information on configuring the jasperserver.license for all certified application servers in the *JasperReports Server Installation Guide*.
