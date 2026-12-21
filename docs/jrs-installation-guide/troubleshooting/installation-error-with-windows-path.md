# Installation Error with Windows Path

If the path of the war archive exceeds the maximum length allowed by Windows, you'll get an error message like the one shown below.

| <code>java.io.IOException: Cannot run program &quot;C:&#92;Program Files&#92;Java&#92;jdkx.x.x&#95;xx&#92;jre&#92;bin&#92;java.exe&quot;: CreateProcess error=206, The filename or extension is too long at java.lang.ProcessBuilder.start(ProcessBuilder.java:460) at java.lang.Runtime.exec(Runtime.java:593)</code> |
|---|

You'll need to move the war archive to reduce the path length. More information is available from Microsoft at:
[http://msdn.microsoft.com/en-us/library/windows/desktop/aa365247(v=vs.85).aspx](http://msdn.microsoft.com/en-us/library/windows/desktop/aa365247(v=vs.85).aspx).
