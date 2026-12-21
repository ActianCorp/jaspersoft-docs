# Setting Java Properties

Edit the WebLogic startup script for your platform to include the settings described in the following tables. Substitute the location of your JasperReports Server license file where necessary:

| WebLogic Startup Settings on Windows |   |
|---|---|
| Filename | &lt;wl-domain&gt;\\bin\\startWebLogic.cmd |
| Settings | set JAVA_OPTIONS=%JAVA_OPTIONS% <br>-Djs.license.directory=C:\\&lt;js-install&gt;\\ <br>-Dfile.encoding=UTF-8 <br>-Dcom.sun.xml.namespace.QName.useCompatibleSerialVersionUID=1.0<br>-Dlog4j.configurationFile=WEB-INF/log4j2.properties <br>-Xms2048m <br>-Xmx4096m <br>-Xss2m |
| Java 11 | set JAVA_OPTS=%JAVA_OPTS% -Djava.locale.providers=COMPAT |
| For Oracle (optional) | set JAVA_OPTIONS=%JAVA_OPTIONS% -Doracle.jdbc.defaultNChar=true |

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | Setting the Oracle localization option, defaultNChar, can substantially impact the performance of JDBC queries. If you don't need to support UTF-8 for your Oracle database, you can omit this setting. |
|---|---|

| WebLogic Startup Settings on Linux |   |
|---|---|
| Filename | &lt;wl-domain&gt;/bin/startWebLogic.sh |
| Settings | export JAVA_OPTIONS="$JAVA_OPTIONS<br>-Djs.license.directory=/home/&lt;user&gt;/weblogic/jasperlicense/ <br>-Dfile.encoding=UTF-8 <br>-Dcom.sun.xml.namespace.QName.useCompatibleSerialVersionUID=1.0<br>-Dlog4j.configurationFile=WEB-INF/log4j2.properties <br>-Xms2048m <br>-Xmx4096m <br>-Xss2m" |
| Java 11 | export JAVA_OPTS="$JAVA_OPTS -Djava.locale.providers=COMPAT" |
| For Oracle (optional) | export JAVA_OPTIONS="$JAVA_OPTIONS -Doracle.jdbc.defaultNChar=true" |

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | Setting the Oracle localization option, defaultNChar, can substantially impact the performance of JDBC queries. If you don't need to support UTF-8 for your Oracle database, you can omit this setting. |
|---|---|
