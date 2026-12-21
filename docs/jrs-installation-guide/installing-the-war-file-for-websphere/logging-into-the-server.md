# Logging into the Server

1. Go to the following URL to log in:

    `http://<hostname>:9080/jasperserver-pro`

    Where &lt;hostname&gt; is localhost, a machine name, or an IP address. The login page should appear after some time to compile the necessary JSP files.
2. Log in with administrative credentials:

| User ID | Password | Description |
|---|---|---|
| <code>superuser</code> | <code>superuser</code> | System-wide administrator |
| <code>jasperadmin</code> | <code>jasperadmin</code> | Administrator for the default organization |

If you have trouble logging in and get the following error message, you may be running at a WebSphere patch level that needs further configuration:

Page cannot be found, HTTP 404 error

Refer to the troubleshooting section [WebSphere Modifications](../troubleshooting/application-server-related-problems.md).

| !!! note<br>    ![](../images/note-icon-ns-28x28-d0c488.png) | !!! note<br>    The first time you log into JasperReports Server, you'll be prompted to opt-in to the JasperReports Server Heartbeat. For more information, refer to [JasperReports Server Heartbeat](../installing-the-war-file-for-production/logging-into-the-server.md). |
|---|---|

Refer to the *JasperReports Server User Guide* to begin adding reports and other resources to JasperReports Server.
