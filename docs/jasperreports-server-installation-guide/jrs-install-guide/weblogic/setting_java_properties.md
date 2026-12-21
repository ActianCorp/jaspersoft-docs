---
title: "Setting Java Properties"
---

# <a id="warweblogic_2240874278_1129811"></a>Setting Java Properties

Edit the WebLogic startup script for your platform to include the settings described in the following tables. Substitute the location of your JasperReports Server license file where necessary:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">WebLogic Startup Settings on Windows</td>
</tr>
<tr>
<td markdown="span">Filename</td>
<td markdown="span">`<wl-domain>\bin\startWebLogic.cmd`</td>
</tr>
<tr>
<td markdown="span">Settings</td>
<td markdown="span">`set JAVA_OPTIONS=%JAVA_OPTIONS% -Djs.license.directory=C:\<js-install>\ -Dfile.encoding=UTF-8 -Dcom.sun.xml.namespace.QName.useCompatibleSerialVersionUID=1.0-Dlog4j.configurationFile=WEB-INF/log4j2.properties -Xms2048m -Xmx4096m -Xss2m`</td>
</tr>
<tr>
<td markdown="span">Java 11</td>
<td markdown="span">`set JAVA_OPTS=%JAVA_OPTS% -Djava.locale.providers=COMPAT`</td>
</tr>
<tr>
<td markdown="span">For Oracle (optional)</td>
<td markdown="span">`set JAVA_OPTIONS=%JAVA_OPTIONS% -Doracle.jdbc.defaultNChar=true`</td>
</tr>
</table>

!!! note "Note"

    Setting the Oracle localization option, defaultNChar, can substantially impact the performance of JDBC queries. If you don't need to support UTF-8 for your Oracle database, you can omit this setting.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">WebLogic Startup Settings on Linux</td>
</tr>
<tr>
<td markdown="span">Filename</td>
<td markdown="span">`<wl-domain>/bin/startWebLogic.sh`</td>
</tr>
<tr>
<td markdown="span">Settings</td>
<td markdown="span">`export JAVA_OPTIONS="$JAVA_OPTIONS-Djs.license.directory=/home/<user>/weblogic/jasperlicense/ -Dfile.encoding=UTF-8 -Dcom.sun.xml.namespace.QName.useCompatibleSerialVersionUID=1.0-Dlog4j.configurationFile=WEB-INF/log4j2.properties -Xms2048m -Xmx4096m -Xss2m"`</td>
</tr>
<tr>
<td markdown="span">Java 11</td>
<td markdown="span">`export JAVA_OPTS="$JAVA_OPTS -Djava.locale.providers=COMPAT"`</td>
</tr>
<tr>
<td markdown="span">For Oracle (optional)</td>
<td markdown="span">`export JAVA_OPTIONS="$JAVA_OPTIONS -Doracle.jdbc.defaultNChar=true"`</td>
</tr>
</table>

!!! note "Note"

    Setting the Oracle localization option, `defaultNChar`, can substantially impact the performance of JDBC queries. If you don't need to support UTF-8 for your Oracle database, you can omit this setting.
