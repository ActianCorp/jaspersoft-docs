# Logging In

Launch JasperReports Server by entering `http://<hostname>:8080/jasperserver-pro` in a web browser, where &lt;`hostname>` is the name of the computer that hosts JasperReports Server. The Login page appears.

![](../../images/js-login-fullpage-530x339-08319e.png)

*Figure 1: Jaspersoft Login Page*

!!! note
    To log in to the server, JavaScript and cookies must be enabled in your browser.

Before logging in, review the information on the login page. There are links to the online help and additional resources.

You can log in as the following users:

- **superuser/superuser** to manage configuration and organizations .
- **jasperadmin/jasperadmin** to manage a single organization.
- **joeuser/joeuser** to see an end user's view.
- **demo/demo** to view the demo dashboard, if samples were installed.

    !!! warning
        For security reasons, administrators should always change the default passwords immediately after installing JasperReports Server, as described in the JasperReports Server Administrator Guide.

**To log in to the server**

1. Enter your user ID and password.

    !!! note
        If you installed an evaluation server with the sample data, you can log in with the sample user IDs and passwords. For more information, click **Need help logging in?**

        If the Organization field appears in the Login panel, enter the ID or alias of your organization. If you don’t know it, contact your administrator. For more information, see [Logging into a Server with Multiple Organizations](logging-into-a-server-with-multiple-orga.md).

        The default administrator login credentials are superuser/superuser and jasperadmin/jasperadmin.

2. If you want to use a different locale and time zone than the server uses, click **Show locale & time zone**.

    The Locale and Time zone fields appear in the Login panel. Select your locale and time zone from the dropdown menus.
3. Click **Login**.

    If you entered a valid user ID and password, the server displays the Getting Started page, as shown in [Getting Started Page](../the-getting-started-page.md).
